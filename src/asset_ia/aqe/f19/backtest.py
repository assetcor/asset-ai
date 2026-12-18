"""Backtests de couverture. F19.4. Kupiec (inconditionnel) et Christoffersen (indépendance).

Le seuil du χ² est à sourcer (critical_value). Les zones Bâle (traffic light)
ne sont pas codées : V-AR-03.
"""

from __future__ import annotations

from decimal import Decimal
from typing import List, Sequence

from asset_ia.aqe.money import decimal
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, AssetError


def _ln(value: Decimal) -> Decimal:
    if value <= 0:
        raise AssetError(INPUT_INVALID, "logarithme d'une grandeur non positive")
    return value.ln()


def _exceptions(hits: Sequence[object]) -> List[int]:
    if not isinstance(hits, (list, tuple)) or not hits:
        raise AssetError(INPUT_INVALID, "exceptions exige une liste non vide")
    flags = []
    for index, item in enumerate(hits):
        if item in {0, 1, True, False}:
            flags.append(1 if item else 0)
            continue
        if item in {"0", "1", "true", "false"}:
            flags.append(1 if item in {"1", "true"} else 0)
            continue
        raise AssetError(INPUT_INVALID, f"exceptions[{index}] n'est pas 0/1")
    return flags


def kupiec_lr(n: int, x: int, p: Decimal) -> Decimal:
    if n <= 0:
        raise AssetError(INSUFFICIENT_DATA, "Kupiec : n nul")
    if x < 0 or x > n:
        raise AssetError(INPUT_INVALID, "Kupiec : x hors [0, n]")
    if p <= 0 or p >= 1:
        raise AssetError(INPUT_INVALID, "Kupiec : p hors (0, 1)")
    pi = Decimal(x) / Decimal(n)
    null = Decimal(n - x) * _ln(1 - p)
    if x:
        null += Decimal(x) * _ln(p)
    alt = Decimal(0)
    if n - x:
        if pi == 1:
            raise AssetError(INPUT_INVALID, "Kupiec : toutes les observations sont des exceptions")
        alt += Decimal(n - x) * _ln(1 - pi)
    if x:
        if pi == 0:
            alt += Decimal(0)
        else:
            alt += Decimal(x) * _ln(pi)
    return Decimal(-2) * (null - alt)


def christoffersen_ind(flags: List[int]):
    if len(flags) < 3:
        raise AssetError(INSUFFICIENT_DATA, "Christoffersen : au moins trois observations")
    n00 = n01 = n10 = n11 = 0
    for prev, curr in zip(flags, flags[1:]):
        if prev == 0 and curr == 0:
            n00 += 1
        elif prev == 0 and curr == 1:
            n01 += 1
        elif prev == 1 and curr == 0:
            n10 += 1
        else:
            n11 += 1
    n0 = n00 + n01
    n1 = n10 + n11
    n = n0 + n1
    if n0 == 0 or n1 == 0 or n == 0:
        raise AssetError(INSUFFICIENT_DATA, "Christoffersen : une cellule de transition est vide")
    pi01 = Decimal(n01) / Decimal(n0)
    pi11 = Decimal(n11) / Decimal(n1)
    pi = Decimal(n01 + n11) / Decimal(n)
    if pi == 0 or pi == 1:
        raise AssetError(INSUFFICIENT_DATA, "Christoffersen : aucune ou que des exceptions")

    def _term(count: int, prob: Decimal) -> Decimal:
        if count == 0:
            return Decimal(0)
        if prob == 1:
            return Decimal(0)
        if prob <= 0:
            raise AssetError(INPUT_INVALID, "Christoffersen : probabilité de transition dégénérée")
        return Decimal(count) * _ln(prob)

    ind = Decimal(n - (n01 + n11)) * _ln(1 - pi) + Decimal(n01 + n11) * _ln(pi)
    markov = (
        _term(n00, 1 - pi01)
        + _term(n01, pi01)
        + _term(n10, 1 - pi11)
        + _term(n11, pi11)
    )
    return Decimal(-2) * (ind - markov), {
        "n00": n00,
        "n01": n01,
        "n10": n10,
        "n11": n11,
    }


def compute_kupiec(inputs: dict) -> dict:
    if inputs.get("critical_value") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "seuil χ² (critical_value) obligatoire, à sourcer")
    flags = _exceptions(inputs.get("exceptions"))
    n = len(flags)
    x = sum(flags)
    p = decimal(inputs.get("p"), "p")
    statistic = kupiec_lr(n, x, p)
    critical = decimal(inputs.get("critical_value"), "critical_value")
    return {
        "value": statistic,
        "unit": "1",
        "rejects_unconditional_coverage": statistic > critical,
        "n": str(n),
        "exceptions": str(x),
        "p": format(p, "f"),
        "critical_value": format(critical, "f"),
        "test": "kupiec",
    }


def compute_christoffersen(inputs: dict) -> dict:
    if inputs.get("critical_value") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "seuil χ² (critical_value) obligatoire, à sourcer")
    flags = _exceptions(inputs.get("exceptions"))
    statistic, cells = christoffersen_ind(flags)
    critical = decimal(inputs.get("critical_value"), "critical_value")
    return {
        "value": statistic,
        "unit": "1",
        "rejects_independence": statistic > critical,
        "critical_value": format(critical, "f"),
        "n00": str(cells["n00"]),
        "n01": str(cells["n01"]),
        "n10": str(cells["n10"]),
        "n11": str(cells["n11"]),
        "test": "christoffersen_independence",
    }
