"""Fiches F1 exposées au moteur. Catalogue famille 1, couche 1."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

from asset_ia.aqe.f1 import calendar, curve, daycount, npv, rates, returns
from asset_ia.aqe.spec import MethodSpec, Precondition
from asset_ia.errors import OUT_OF_DOMAIN, PRECONDITION_FAILED


def _tool(method_id, question, compute, *, limitations=(), alternatives=(), preconditions=(), when_not=""):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f01",
        level="N1",
        question=question,
        when_to_use="Outil de la couche 1, appelé par les autres familles.",
        when_not_to_use=when_not or "Hors du domaine documenté de la fiche.",
        limitations=tuple(limitations),
        alternatives=tuple(alternatives),
        implementation_status="verifie",
        preconditions=tuple(preconditions),
        compute=compute,
    )


def _gordon_domain(inputs: dict) -> bool:
    try:
        growth = Decimal(str(inputs.get("growth")))
        rate = Decimal(str(inputs.get("rate")))
    except (InvalidOperation, TypeError, ValueError):
        return True
    return growth < rate


def _conventional_flows(inputs: dict) -> bool:
    flows = inputs.get("cashflows")
    if not isinstance(flows, list):
        return True
    try:
        amounts = [Decimal(str(item if not isinstance(item, dict) else item.get("amount"))) for item in flows]
    except (InvalidOperation, TypeError, ValueError):
        return True
    return npv.sign_changes(amounts) == 1


SPECS = (
    _tool(
        "f1.conventions.day_count",
        "Quelle fraction d'année sépare deux dates, selon la base de jours du contrat ?",
        daycount.compute,
        limitations=("Calendriers de place non chargés.",),
        when_not="Sans base de jours explicite.",
    ),
    _tool(
        "f1.conventions.business_day",
        "Quel jour ouvré après ajustement Following / Modified Following / Preceding ?",
        calendar.compute,
        limitations=("Seule la grille weekends_only est implémentée.",),
    ),
    _tool(
        "f1.conventions.rate_convert",
        "Quel taux équivalent après conversion de composition ?",
        rates.compute_convert,
        when_not="Périodicité du nominal absente.",
    ),
    _tool(
        "f1.conventions.annualisation",
        "Combien de périodes par an pour cette classe d'actifs ?",
        rates.compute_annualization,
        limitations=("Table F1.1 : actions 252, crypto 365.",),
    ),
    _tool(
        "f1.discount.factor",
        "Quel facteur d'actualisation pour ce taux, cet horizon et cette composition ?",
        rates.compute_discount,
    ),
    _tool(
        "f1.npv.npv",
        "Quelle valeur actuelle nette pour ces flux et ce taux ?",
        npv.compute_npv,
        limitations=("La convention t=0 / t=1 doit être fournie (F1-P04).",),
        alternatives=({"method_id": "f1.npv.irr", "reason": "si la question porte sur le taux interne"},),
    ),
    _tool(
        "f1.npv.irr",
        "Quel taux interne de rentabilité, s'il est unique ?",
        npv.compute_irr,
        preconditions=(
            Precondition(
                test_id="f1.npv.irr.unique",
                blocking=True,
                failure_code=PRECONDITION_FAILED,
                description="TRI : flux non conventionnels, racine non unique",
                check=_conventional_flows,
                alternative="VAN ou MIRR",
            ),
        ),
        alternatives=({"method_id": "f1.npv.mirr", "reason": "plusieurs changements de signe"},),
    ),
    _tool(
        "f1.npv.mirr",
        "Quel MIRR avec taux de financement et de réinvestissement distincts ?",
        npv.compute_mirr,
    ),
    _tool(
        "f1.npv.xnpv",
        "Quelle VAN pour des flux à dates irrégulières ?",
        npv.compute_xnpv,
        limitations=("La base de jours est obligatoire (F1-P05).",),
    ),
    _tool(
        "f1.npv.xirr",
        "Quel XIRR, s'il est unique, avec la base de jours du contrat ?",
        npv.compute_xirr,
        preconditions=(
            Precondition(
                test_id="f1.npv.xirr.unique",
                blocking=True,
                failure_code=PRECONDITION_FAILED,
                description="XIRR : racine non unique ou aucun changement de signe",
                check=_conventional_flows,
                alternative="XNPV",
            ),
        ),
    ),
    _tool(
        "f1.rentes.gordon",
        "Quelle valeur d'une perpétuité croissante (Gordon) ?",
        npv.compute_gordon,
        preconditions=(
            Precondition(
                test_id="f1.rentes.gordon.domain",
                blocking=True,
                failure_code=OUT_OF_DOMAIN,
                description="Gordon : g >= r",
                check=_gordon_domain,
            ),
        ),
        when_not="g >= r ; entreprise sans flux prévisibles.",
    ),
    _tool("f1.returns.simple", "Quel rendement simple entre deux prix ?", returns.compute_simple),
    _tool("f1.returns.log", "Quel log-rendement entre deux prix ?", returns.compute_log),
    _tool(
        "f1.returns.end_from_log",
        "Quel prix final correspondant à un log-rendement ?",
        returns.compute_end_from_log,
    ),
    _tool(
        "f1.returns.geometric_mean",
        "Quelle moyenne géométrique de rendements périodiques ?",
        returns.compute_geometric,
        when_not="Pour projeter une richesse, ne pas substituer la moyenne arithmétique (F1-P13).",
    ),
    _tool(
        "f1.returns.fisher",
        "Quel rendement réel exact (Fisher) ?",
        returns.compute_fisher,
        limitations=("Pas de raccourci nominal − inflation (F1-P17).",),
    ),
    _tool(
        "f1.returns.fx",
        "Quel rendement en devise, terme croisé compris ?",
        returns.compute_fx,
        limitations=("Pas de somme r_loc + r_fx (F1-P18).",),
    ),
    _tool(
        "f1.returns.annualize",
        "Quel rendement annualisé selon la table F1.1 ?",
        returns.compute_annualize,
    ),
    _tool(
        "f1.curve.log_linear_df",
        "Quel facteur d'actualisation interpolé (log-linéaire) ?",
        curve.compute,
        limitations=("Pas d'interpolation linéaire sur les taux (F1-P19). Pas d'extrapolation (F1-P20).",),
    ),
)
