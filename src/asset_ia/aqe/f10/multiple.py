"""Corrections de tests multiples. F10.5. Bonferroni, Holm, Šidák, BH. Pas de DSR."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.money import decimal, decimals, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError

METHODS = frozenset({"bonferroni", "holm", "sidak", "benjamini_hochberg"})
ONE = Decimal(1)


def compute(inputs: dict) -> dict:
    if inputs.get("method") in (None, ""):
        raise AssetError(
            AMBIGUOUS_INPUT,
            "méthode F10.5 obligatoire (bonferroni, holm, sidak, benjamini_hochberg)",
        )
    method = require_text(inputs.get("method"), "method", METHODS)
    values = decimals(inputs.get("p_values"), "p_values")
    for index, value in enumerate(values):
        if value < 0 or value > ONE:
            raise AssetError(INPUT_INVALID, f"p_values[{index}] hors [0, 1]")
    m = Decimal(len(values))
    if method == "bonferroni":
        adjusted = [_cap(item * m) for item in values]
    elif method == "sidak":
        adjusted = [_cap(ONE - (ONE - item) ** int(m)) for item in values]
    elif method == "holm":
        adjusted = _holm(values)
    else:
        adjusted = _bh(values)
    return {
        "value": adjusted[0],
        "unit": inputs.get("unit") or "1",
        "adjusted": [format(item, "f") for item in adjusted],
        "m": format(m, "f"),
        "method": method,
    }


def _cap(value: Decimal) -> Decimal:
    if value > ONE:
        return ONE
    return value


def _holm(values: list) -> list:
    order = sorted(range(len(values)), key=lambda index: (values[index], index))
    m = len(values)
    raw = []
    for rank, index in enumerate(order, start=1):
        raw.append(_cap(values[index] * Decimal(m - rank + 1)))
    monotone = []
    running = Decimal(0)
    for item in raw:
        running = item if item > running else running
        monotone.append(_cap(running))
    result = [ONE] * m
    for rank, index in enumerate(order):
        result[index] = monotone[rank]
    return result


def _bh(values: list) -> list:
    order = sorted(range(len(values)), key=lambda index: (values[index], index))
    m = len(values)
    scaled = []
    for rank, index in enumerate(order, start=1):
        scaled.append(_cap(values[index] * Decimal(m) / Decimal(rank)))
    monotone = [ONE] * m
    running = ONE
    for pos in range(m - 1, -1, -1):
        running = scaled[pos] if scaled[pos] < running else running
        monotone[pos] = running
    result = [ONE] * m
    for rank, index in enumerate(order):
        result[index] = monotone[rank]
    return result
