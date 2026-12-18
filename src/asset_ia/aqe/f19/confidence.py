"""confidence_status. F19.11. Jamais un seul chiffre ; composantes publiées.

Les seuils (n_min, accord maximal) sont des paramètres d'entrée, pas des
constantes réglementaires (V-AR-03).
"""

from __future__ import annotations

from asset_ia.aqe.money import decimal
from asset_ia.errors import INPUT_INVALID, AssetError

STATUSES = frozenset({"eleve", "moyen", "faible", "non_calculable"})


def assess(inputs: dict, *, n=None, checks_failed: bool = False, method_spread=None) -> dict:
    if inputs.get("n_min") in (None, ""):
        return {
            "status": "non_calculable",
            "components": {"reason": "n_min absent : F19.11 non paramétré"},
        }
    minimum = decimal(inputs.get("n_min"), "n_min")
    if n is None:
        if inputs.get("n") in (None, ""):
            return {
                "status": "non_calculable",
                "components": {"reason": "effectif n absent"},
            }
        n = decimal(inputs.get("n"), "n")
    else:
        n = decimal(n, "n")
    sample_ok = n >= minimum
    spread_ok = None
    if method_spread is not None and inputs.get("max_method_spread") not in (None, ""):
        spread_ok = decimal(method_spread, "method_spread") <= decimal(
            inputs.get("max_method_spread"), "max_method_spread"
        )
    if checks_failed or not sample_ok or spread_ok is False:
        status = "faible"
    elif spread_ok is None and sample_ok:
        status = "moyen"
    else:
        status = "eleve"
    return {
        "status": status,
        "components": {
            "sample_ok": sample_ok,
            "n": format(n, "f"),
            "n_min": format(minimum, "f"),
            "checks_failed": checks_failed,
            "spread_ok": spread_ok,
        },
    }


def compute(inputs: dict) -> dict:
    status = assess(
        inputs,
        n=inputs.get("n"),
        checks_failed=inputs.get("checks_failed") is True,
        method_spread=inputs.get("method_spread"),
    )
    if status["status"] not in STATUSES:
        raise AssetError(INPUT_INVALID, "statut de confiance hors vocabulaire")
    return {"value": status["status"], "unit": "1", **status}
