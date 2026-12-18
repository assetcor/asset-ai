"""Fiches F10 / F11 exposées au moteur. Couche 1, S2.3."""

from __future__ import annotations

from asset_ia.aqe.f10 import describe, multiple, ols, preconditions, seed
from asset_ia.aqe.f11 import diagnostics, stationarity, unitroot
from asset_ia.aqe.spec import MethodSpec


def _tool(method_id, family, question, compute, limitations=(), when_not=""):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family=family,
        level="N1",
        question=question,
        when_to_use="Outil de la couche 1.",
        when_not_to_use=when_not or "Hors du domaine documenté de la fiche.",
        limitations=tuple(limitations),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=compute,
    )


SPECS = (
    _tool(
        "f10.describe.quantile",
        "f10",
        "Quel quantile, avec quelle convention Hyndman-Fan ?",
        describe.compute,
        limitations=("Type Hyndman-Fan obligatoire. Pas de comblement silencieux. La moyenne n'est jamais le seul chiffre.",),
        when_not="Sans type de quantile ; sans politique de manquants.",
    ),
    _tool(
        "f10.describe.share_positive",
        "f10",
        "Quelle part d'observations strictement positives ?",
        describe.compute_share_positive,
        when_not="Sans politique de manquants.",
    ),
    _tool(
        "f10.precondition.run",
        "f10",
        "Cette précondition du registre F10.4 est-elle satisfaite ?",
        preconditions.compute,
    ),
    _tool(
        "f10.regression.ols",
        "f10",
        "Quels coefficients OLS, R² ajusté, VIF et Durbin-Watson ?",
        ols.compute,
        limitations=("Pas d'imputation. Pas d'inférence causale.",),
    ),
    _tool(
        "f10.multiple.adjust",
        "f10",
        "Quelles p-valeurs ajustées pour des comparaisons multiples ?",
        multiple.compute,
        limitations=(
            "Bonferroni, Holm, Šidák, Benjamini-Hochberg seulement. "
            "Pas de DSR, PBO, White RC, Romano-Wolf. Pas de seuil t Harvey en dur.",
        ),
        when_not="Sans méthode F10.5 explicite.",
    ),
    _tool(
        "f10.reproducibility.seed",
        "f10",
        "Quelle graine est enregistrée pour ce tirage ?",
        seed.compute,
        limitations=("Le générateur PCG64 n'est pas encore branché.",),
    ),
    _tool(
        "f11.stationarity.adf",
        "f11",
        "Quelle statistique ADF, comparée à un seuil MacKinnon sourcé ?",
        unitroot.compute_adf,
        limitations=("Le seuil MacKinnon n'est pas une constante interne.",),
        when_not="Sans seuil sourcé ; un test ADF seul (F11-P03).",
    ),
    _tool(
        "f11.stationarity.kpss",
        "f11",
        "Quelle statistique KPSS, comparée à un seuil sourcé ?",
        unitroot.compute_kpss,
        limitations=("Le seuil KPSS n'est pas une constante interne.",),
        when_not="Sans seuil sourcé ; un test KPSS seul (F11-P03).",
    ),
    _tool(
        "f11.stationarity.joint",
        "f11",
        "Quelle lecture conjointe ADF + KPSS (matrice 2×2) ?",
        stationarity.compute,
        when_not="Un seul test de racine unitaire (F11-P03).",
    ),
    _tool(
        "f11.series.ljung_box",
        "f11",
        "La série est-elle un bruit blanc (Ljung-Box) ?",
        diagnostics.compute_ljung_box,
        limitations=("Seuil χ² à sourcer.",),
    ),
    _tool(
        "f11.series.arch_lm",
        "f11",
        "Reste-t-il de l'ARCH (ARCH-LM) ?",
        diagnostics.compute_arch_lm,
        limitations=("Seuil χ² à sourcer.",),
    ),
    _tool(
        "f11.series.pipeline",
        "f11",
        "Quel état du pipeline de qualification à sept étapes ?",
        stationarity.compute_pipeline,
        limitations=("Saisonnalité et ruptures non exécutées tant que F11.1/11.8 ne sont pas complets.",),
        when_not="Série révisée sans vintage (F11-P01).",
    ),
)
