"""Ljung-Box et ARCH-LM. Étapes 5 et 6 du pipeline F11.14.

Les seuils du χ² sont à sourcer : critical_value est obligatoire.
"""

from __future__ import annotations

from decimal import Decimal
from typing import List

from asset_ia.aqe.f10.ols import ols
from asset_ia.aqe.f10.series import read_series
from asset_ia.aqe.money import decimal
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, AssetError


def _sample(values: object, label: str) -> List[Decimal]:
    series = read_series(values, label)
    if any(item is None for item in series):
        raise AssetError(INSUFFICIENT_DATA, "valeurs manquantes : comblement silencieux interdit")
    return [item for item in series if item is not None]


def _int_ge(value: object, label: str, minimum: int) -> int:
    number = int(decimal(value, label))
    if isinstance(value, bool) or Decimal(number) != decimal(value, label):
        raise AssetError(INPUT_INVALID, f"{label} doit être un entier")
    if number < minimum:
        raise AssetError(INPUT_INVALID, f"{label} < {minimum}")
    return number


def _acf(sample: List[Decimal], lag: int) -> Decimal:
    n = len(sample)
    mu = sum(sample, Decimal(0)) / Decimal(n)
    den = sum((item - mu) ** 2 for item in sample)
    if den == 0:
        raise AssetError(INPUT_INVALID, "autocorrélation : variance nulle")
    num = sum((sample[t] - mu) * (sample[t - lag] - mu) for t in range(lag, n))
    return num / den


def ljung_box(sample: List[Decimal], lags: int) -> Decimal:
    n = Decimal(len(sample))
    if len(sample) <= lags:
        raise AssetError(INSUFFICIENT_DATA, "Ljung-Box : série trop courte pour les retards")
    total = Decimal(0)
    for lag in range(1, lags + 1):
        rho = _acf(sample, lag)
        total += (rho ** 2) / (n - Decimal(lag))
    return n * (n + 2) * total


def arch_lm(sample: List[Decimal], lags: int) -> Decimal:
    if len(sample) <= lags + 1:
        raise AssetError(INSUFFICIENT_DATA, "ARCH-LM : série trop courte")
    mu = sum(sample, Decimal(0)) / Decimal(len(sample))
    squares = [(item - mu) ** 2 for item in sample]
    y = squares[lags:]
    x = []
    for t in range(lags, len(squares)):
        row = [Decimal(1)]
        for lag in range(1, lags + 1):
            row.append(squares[t - lag])
        x.append(row)
    fitted = ols(y, x)
    return Decimal(fitted["n"]) * fitted["r_squared"]


def compute_ljung_box(inputs: dict) -> dict:
    if inputs.get("critical_value") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "seuil χ² (critical_value) obligatoire, à sourcer")
    critical = decimal(inputs.get("critical_value"), "critical_value")
    lags = _int_ge(inputs.get("lags"), "lags", 1)
    statistic = ljung_box(_sample(inputs.get("values"), "values"), lags)
    return {
        "value": statistic,
        "unit": "1",
        "rejects_white_noise": statistic > critical,
        "critical_value": format(critical, "f"),
        "lags": str(lags),
    }


def compute_arch_lm(inputs: dict) -> dict:
    if inputs.get("critical_value") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "seuil χ² (critical_value) obligatoire, à sourcer")
    critical = decimal(inputs.get("critical_value"), "critical_value")
    lags = _int_ge(inputs.get("lags"), "lags", 1)
    statistic = arch_lm(_sample(inputs.get("values"), "values"), lags)
    return {
        "value": statistic,
        "unit": "1",
        "rejects_no_arch": statistic > critical,
        "critical_value": format(critical, "f"),
        "lags": str(lags),
    }
