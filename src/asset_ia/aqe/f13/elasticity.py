"""Élasticité-prix. F13.2. Pas d'OLS sur un équilibre (F13-P01)."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.money import decimal
from asset_ia.errors import INSUFFICIENT_DATA, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError

LARGE_SHOCK = Decimal("0.2")


def arc(p0: Decimal, p1: Decimal, q0: Decimal, q1: Decimal) -> Decimal:
    mid_p = (p0 + p1) / 2
    mid_q = (q0 + q1) / 2
    if mid_p == 0 or mid_q == 0:
        raise AssetError(OUT_OF_DOMAIN, "élasticité d'arc : milieu nul")
    if p1 == p0:
        raise AssetError(OUT_OF_DOMAIN, "élasticité d'arc : prix inchangé")
    return ((q1 - q0) / mid_q) / ((p1 - p0) / mid_p)


def compute_arc(inputs: dict) -> dict:
    p0 = decimal(inputs.get("p0"), "p0")
    p1 = decimal(inputs.get("p1"), "p1")
    q0 = decimal(inputs.get("q0"), "q0")
    q1 = decimal(inputs.get("q1"), "q1")
    value = arc(p0, p1, q0, q1)
    warnings = []
    shock = abs((p1 - p0) / ((p0 + p1) / 2))
    if shock > LARGE_SHOCK:
        warnings.append("choc large : élasticité d'arc approximative (F13-P02)")
    if value > 0:
        warnings.append("signe positif : atypique pour une demande (Giffen possible)")
    return {
        "value": format(value, "f"),
        "unit": str(inputs.get("unit") or "1"),
        "formula": "arc_midpoint",
        "identification": "exogenous",
        "warnings": warnings,
    }


def compute_iv(_inputs: dict) -> dict:
    raise AssetError(
        PRECONDITION_FAILED,
        "2SLS (F10.6) non branché ; pas d'instrument inventé",
        "attendre F10.6 IV ou fournir une variation exogène",
    )


def compute_panel(_inputs: dict) -> dict:
    raise AssetError(
        PRECONDITION_FAILED,
        "panel à effets fixes non branché",
        "attendre le panel ou fournir une variation exogène",
    )


def compute_unidentified(_inputs: dict) -> dict:
    raise AssetError(
        INSUFFICIENT_DATA,
        "non identifié ; pas de valeur de littérature inventée (F13-P01)",
    )


def _require_design(expected: str):
    def check(inputs: dict) -> bool:
        return inputs.get("identification_design") == expected

    return check
