"""Valeur temps. F1.2, F1.3. Convention t=0 / t=1 obligatoire."""

from __future__ import annotations

from decimal import Decimal
from typing import List, Sequence, Tuple

from asset_ia.aqe.f1.daycount import parse_date, require_basis, year_fraction
from asset_ia.aqe.f1.solvers import brent
from asset_ia.aqe.money import decimal, decimals, require_text
from asset_ia.errors import (
    AMBIGUOUS_INPUT,
    INSUFFICIENT_DATA,
    INPUT_INVALID,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)

TIMINGS = frozenset({"t0", "t1"})


def require_timing(value: object) -> str:
    if value is None or value == "":
        raise AssetError(AMBIGUOUS_INPUT, "convention t=0 / t=1 non précisée")
    return require_text(value, "timing", TIMINGS)


def sign_changes(flows: Sequence[Decimal]) -> int:
    signs = [1 if item > 0 else -1 for item in flows if item != 0]
    if not signs:
        return 0
    return sum(1 for index in range(1, len(signs)) if signs[index] != signs[index - 1])


def npv(flows: Sequence[Decimal], rate: Decimal, timing: str) -> Decimal:
    if rate <= -1:
        raise AssetError(OUT_OF_DOMAIN, "taux d'actualisation hors domaine")
    total = Decimal(0)
    for index, amount in enumerate(flows):
        exponent = index if timing == "t0" else index + 1
        total += amount / ((1 + rate) ** exponent)
    return total


def npv_derivative(flows: Sequence[Decimal], rate: Decimal, timing: str) -> Decimal:
    total = Decimal(0)
    for index, amount in enumerate(flows):
        exponent = index if timing == "t0" else index + 1
        if exponent == 0:
            continue
        total -= exponent * amount / ((1 + rate) ** (exponent + 1))
    return total


def irr(flows: Sequence[Decimal], timing: str) -> Decimal:
    if len(flows) < 2:
        raise AssetError(INSUFFICIENT_DATA, "TRI : au moins deux flux")
    changes = sign_changes(flows)
    if changes == 0:
        raise AssetError(PRECONDITION_FAILED, "TRI : aucun changement de signe", "VAN")
    if changes != 1:
        raise AssetError(
            PRECONDITION_FAILED,
            "TRI : flux non conventionnels, racine non unique",
            "VAN ou MIRR",
        )

    def objective(rate: Decimal) -> Decimal:
        return npv(flows, rate, timing)

    grid = [Decimal("-0.9"), Decimal("-0.5"), Decimal("0"), Decimal("0.1"), Decimal("0.5"), Decimal("1"), Decimal("5")]
    for left, right in zip(grid, grid[1:]):
        try:
            if objective(left) == 0:
                return left
            if objective(left) * objective(right) <= 0:
                return brent(objective, left, right)
        except AssetError:
            continue
    raise AssetError(PRECONDITION_FAILED, "TRI : racine introuvable sur la grille", "VAN")


def mirr(flows: Sequence[Decimal], finance_rate: Decimal, reinvest_rate: Decimal) -> Decimal:
    if len(flows) < 2:
        raise AssetError(INSUFFICIENT_DATA, "MIRR : au moins deux flux")
    n = len(flows) - 1
    if n <= 0:
        raise AssetError(INSUFFICIENT_DATA, "MIRR : horizon nul")
    negative = Decimal(0)
    positive = Decimal(0)
    for index, amount in enumerate(flows):
        if amount < 0:
            negative += amount / ((1 + finance_rate) ** index)
        elif amount > 0:
            positive += amount * ((1 + reinvest_rate) ** (n - index))
    if negative == 0 or positive == 0:
        raise AssetError(PRECONDITION_FAILED, "MIRR : il faut des flux positifs et négatifs", "VAN")
    ratio = positive / (-negative)
    if ratio <= 0:
        raise AssetError(OUT_OF_DOMAIN, "MIRR hors domaine")
    return ratio ** (Decimal(1) / Decimal(n)) - 1


def xnpv(points: Sequence[Tuple[object, Decimal]], rate: Decimal, basis: str) -> Decimal:
    if rate <= -1:
        raise AssetError(OUT_OF_DOMAIN, "taux d'actualisation hors domaine")
    if len(points) < 2:
        raise AssetError(INSUFFICIENT_DATA, "XNPV : au moins deux flux")
    dated = [(parse_date(moment, "date"), amount) for moment, amount in points]
    origin = min(item[0] for item in dated)
    total = Decimal(0)
    for moment, amount in dated:
        fraction = year_fraction(origin, moment, basis)
        total += amount / ((1 + rate) ** fraction)
    return total


def xirr(points: Sequence[Tuple[object, Decimal]], basis: str) -> Decimal:
    amounts = [amount for _moment, amount in points]
    changes = sign_changes(amounts)
    if changes != 1:
        raise AssetError(
            PRECONDITION_FAILED,
            "XIRR : racine non unique ou aucun changement de signe",
            "XNPV",
        )

    def objective(rate: Decimal) -> Decimal:
        return xnpv(points, rate, basis)

    grid = [Decimal("-0.9"), Decimal("-0.5"), Decimal("0"), Decimal("0.1"), Decimal("0.5"), Decimal("1"), Decimal("5")]
    for left, right in zip(grid, grid[1:]):
        try:
            if objective(left) * objective(right) <= 0:
                return brent(objective, left, right)
        except AssetError:
            continue
    raise AssetError(PRECONDITION_FAILED, "XIRR : racine introuvable", "XNPV")


def gordon(next_dividend: Decimal, rate: Decimal, growth: Decimal) -> Decimal:
    if growth >= rate:
        raise AssetError(OUT_OF_DOMAIN, "Gordon : g >= r")
    denom = rate - growth
    return next_dividend / denom


def _flows(inputs: dict) -> List[Decimal]:
    return decimals(inputs.get("cashflows"), "cashflows")


def _points(inputs: dict) -> List[Tuple[str, Decimal]]:
    rows = inputs.get("cashflows")
    if not isinstance(rows, list) or not rows:
        raise AssetError(INPUT_INVALID, "cashflows exige une liste de {date, amount}")
    points = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise AssetError(INPUT_INVALID, f"cashflows[{index}] illisible")
        points.append((row.get("date"), decimal(row.get("amount"), f"cashflows[{index}].amount")))
    return points


def compute_npv(inputs: dict) -> dict:
    timing = require_timing(inputs.get("timing"))
    rate = decimal(inputs.get("rate"), "rate")
    flows = _flows(inputs)
    value = npv(flows, rate, timing)
    return {"value": value, "unit": inputs.get("unit") or "1", "timing": timing}


def compute_irr(inputs: dict) -> dict:
    timing = require_timing(inputs.get("timing"))
    flows = _flows(inputs)
    value = irr(flows, timing)
    return {"value": value, "unit": "1", "timing": timing, "sign_changes": str(sign_changes(flows))}


def compute_mirr(inputs: dict) -> dict:
    flows = _flows(inputs)
    finance = decimal(inputs.get("finance_rate"), "finance_rate")
    reinvest = decimal(inputs.get("reinvest_rate"), "reinvest_rate")
    return {"value": mirr(flows, finance, reinvest), "unit": "1"}


def compute_xnpv(inputs: dict) -> dict:
    basis = require_basis(inputs.get("day_basis"))
    rate = decimal(inputs.get("rate"), "rate")
    value = xnpv(_points(inputs), rate, basis)
    return {"value": value, "unit": inputs.get("unit") or "1", "day_basis": basis}


def compute_xirr(inputs: dict) -> dict:
    basis = require_basis(inputs.get("day_basis"))
    value = xirr(_points(inputs), basis)
    return {"value": value, "unit": "1", "day_basis": basis}


def compute_gordon(inputs: dict) -> dict:
    dividend = decimal(inputs.get("next_dividend"), "next_dividend")
    rate = decimal(inputs.get("rate"), "rate")
    growth = decimal(inputs.get("growth"), "growth")
    return {
        "value": gordon(dividend, rate, growth),
        "unit": inputs.get("unit") or "1",
        "formula": "D1/(r-g)",
    }
