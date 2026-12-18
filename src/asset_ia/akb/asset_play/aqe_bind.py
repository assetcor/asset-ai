"""Rattachement des résultats AAI aux method_id du registre AQE. Module 1, étape 10.

Les chiffres restent ceux du JSON. Un identifiant absent du registre est un refus,
pas un nom inventé.
"""

from __future__ import annotations

from typing import Optional

from asset_ia.akb.asset_play.report import KEYS, LEVELS
from asset_ia.aqe.registry import MethodRegistry, default_registry
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

# Accueil déclaré par le module 1, section 9.1. Seulement des method_id existants.
CATALOG = (
    {
        "key": "volume",
        "method_id": None,
        "gap": "F10.1 / F9.1 : parts et concentration ; F9.1 (poids, HHI) absent du registre",
    },
    {
        "key": "trades_par_sujet",
        "method_id": "f10.describe.quantile",
        "gap": None,
    },
    {
        "key": "ecarts",
        "method_id": "f1.conventions.day_count",
        "gap": None,
    },
    {
        "key": "memes_sujets",
        "method_id": None,
        "gap": "F10.4 tests appariés et F11.9 panel : pas de method_id exposé",
    },
    {
        "key": "lots",
        "method_id": None,
        "gap": "F6.10 FIFO/LIFO/moyen : famille absente du registre",
    },
    {
        "key": "instantane",
        "method_id": None,
        "gap": "F9.1 poids / coût ≠ valeur : seules CAPM et Sharpe sont au registre",
    },
    {
        "key": "groupes",
        "method_id": "f10.precondition.run",
        "precondition_id": "f10.n_min",
        "gap": None,
    },
    {
        "key": "cash",
        "method_id": None,
        "gap": "F9.1 cash et instantané : méthode absente du registre",
    },
    {
        "key": "apres_lot",
        "method_id": "f4.behavior.investors",
        "gap": "F4.13 cataloguée ; formule absente (OUT_OF_DOMAIN) ; F10.3 Wilson non branché",
    },
    {
        "key": "duree",
        "method_id": "f4.behavior.investors",
        "gap": "F4.13 cataloguée ; formule absente (OUT_OF_DOMAIN) ; pas d'effet de disposition calculé",
    },
    {
        "key": "banc_capital",
        "method_id": None,
        "gap": "F12.1 / F12.6 / F10.5 / F19.4 : baselines et métriques de banc absentes ; pas le Monte Carlo uniforme",
    },
    {
        "key": "gains_realisables",
        "method_id": None,
        "gap": "donnée absente : cours des positions ouvertes (registre à collecter)",
    },
    {
        "key": "reactions",
        "method_id": None,
        "gap": "F4.10 études d'événements et F11.1 vintages : F4 absente du registre",
    },
    {
        "key": "risque",
        "method_id": None,
        "gap": "donnée absente : historique de valeur de marché",
    },
    {
        "key": "rang",
        "method_id": None,
        "gap": "donnée absente : rang daté",
    },
    {
        "key": "signal_bitcoin",
        "method_id": "f11.series.pipeline",
        "gap": None,
    },
    {
        "key": "medianes_collectives",
        "method_id": "f10.precondition.run",
        "precondition_id": "f10.n_min",
        "gap": None,
    },
    {
        "key": "deplacement_hebdo",
        "method_id": None,
        "gap": "comparaison de rapports, pas une famille de calcul AQE",
    },
)

_BY_KEY = {item["key"]: item for item in CATALOG}

LEVEL_NOTE = (
    "niveau Play (Établi / Indicatif / Non établi) distinct de F19.11 "
    "confidence_status (eleve / moyen / faible / non_calculable)"
)


def split_status_axes(report_level: str) -> dict:
    if report_level not in LEVELS:
        raise AssetError(INPUT_INVALID, "niveau Play hors vocabulaire ; ce n'est pas F19.11")
    return {
        "report_level": report_level,
        "confidence_status": None,
        "note": LEVEL_NOTE,
    }


def bindings_for(key: str) -> dict:
    item = _BY_KEY.get(key)
    if item is None:
        raise AssetError(INPUT_INVALID, f"clé de résultat inconnue : {key}")
    return dict(item)


def bind_report(report: dict, registry: Optional[MethodRegistry] = None) -> list:
    store = registry if registry is not None else default_registry()
    keys = [item["key"] for item in report["results"]]
    if tuple(keys) != KEYS:
        raise AssetError(INPUT_INVALID, "les 18 clés de résultat doivent suivre l'ordre du module 1")
    if tuple(item["key"] for item in CATALOG) != KEYS:
        raise AssetError(PRECONDITION_FAILED, "catalogue AQE incomplet pour les 18 résultats")
    bound = []
    for result in report["results"]:
        catalog = bindings_for(result["key"])
        method_id = catalog.get("method_id")
        row = {
            "key": result["key"],
            "level": result["level"],
            "n": result["n"],
            "method_id": method_id,
            "method_version": None,
            "family": None,
            "precondition_id": catalog.get("precondition_id"),
            "gap": catalog.get("gap"),
            "parameters": {},
            "status_axes": split_status_axes(result["level"]),
        }
        if method_id:
            spec = store.get(method_id)
            row["method_version"] = spec.method_version
            row["family"] = spec.family
            if method_id == "f10.describe.quantile":
                quantile = report["protocol"]["quantile"]
                row["parameters"] = {
                    "quantile_type": quantile["type"],
                    "quantile_method": quantile["method"],
                }
            if catalog.get("precondition_id"):
                row["parameters"]["n_min"] = report["protocol"]["publish_threshold_subjects"]
        elif not row["gap"]:
            raise AssetError(PRECONDITION_FAILED, f"{result['key']} sans method_id ni trou déclaré")
        bound.append(row)
    return bound
