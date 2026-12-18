"""Quantiles Hyndman-Fan. F10-P03 : le type est obligatoire, jamais un défaut silencieux."""

from __future__ import annotations

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN

from asset_ia.aqe.money import decimal
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError

TYPES = frozenset(range(1, 10))


def require_type(value: object) -> int:
    if value is None or value == "":
        raise AssetError(AMBIGUOUS_INPUT, "convention Hyndman-Fan non précisée")
    number = int(decimal(value, "quantile_type"))
    if number not in TYPES:
        raise AssetError(INPUT_INVALID, "quantile_type doit être 1..9")
    return number


def quantile(sample: list, probability: Decimal, type_number: int) -> Decimal:
    if not sample:
        raise AssetError(INPUT_INVALID, "échantillon vide")
    if probability < 0 or probability > 1:
        raise AssetError(INPUT_INVALID, "probabilité hors [0, 1]")
    ordered = sorted(sample)
    n = Decimal(len(ordered))
    if probability == 0:
        return ordered[0]
    if probability == 1:
        return ordered[-1]
    h = _h(n, probability, type_number)
    if type_number in {1, 2, 3}:
        return _discontinuous(ordered, h, type_number)
    return _continuous(ordered, h)


def _h(n: Decimal, p: Decimal, type_number: int) -> Decimal:
    if type_number == 1:
        return n * p
    if type_number == 2:
        return n * p + Decimal("0.5")
    if type_number == 3:
        return n * p - Decimal("0.5")
    if type_number == 4:
        return n * p
    if type_number == 5:
        return n * p + Decimal("0.5")
    if type_number == 6:
        return (n + 1) * p
    if type_number == 7:
        return (n - 1) * p + 1
    if type_number == 8:
        return (n + Decimal("1") / 3) * p + Decimal("1") / 3
    return (n + Decimal("1") / 4) * p + Decimal("3") / 8


def _index(h: Decimal) -> int:
    j = int(h.to_integral_value(rounding=ROUND_FLOOR))
    return j


def _discontinuous(ordered: list, h: Decimal, type_number: int):
    n = len(ordered)
    if type_number == 1:
        if h == 0:
            return ordered[0]
        j = int(h.to_integral_value(rounding=ROUND_CEILING))
        return ordered[min(n, max(1, j)) - 1]
    if type_number == 2:
        j = int(h.to_integral_value(rounding=ROUND_FLOOR))
        g = h - j
        j = min(n, max(1, j))
        if g == 0 and j < n:
            return (ordered[j - 1] + ordered[j]) / 2
        return ordered[min(n, max(1, int(h.to_integral_value(rounding=ROUND_CEILING)))) - 1]
    j = int((h + Decimal("0.5")).to_integral_value(rounding=ROUND_HALF_EVEN))
    return ordered[min(n, max(1, j)) - 1]


def _continuous(ordered: list, h: Decimal):
    n = len(ordered)
    j = _index(h)
    g = h - j
    if j < 1:
        return ordered[0]
    if j >= n:
        return ordered[-1]
    return ordered[j - 1] + g * (ordered[j] - ordered[j - 1])
