"""ADF et KPSS. F11.2. Un test seul ne conclut jamais (F11-P03).

Les seuils MacKinnon / Kwiatkowski sont des constantes à sourcer : ils
entrent comme critical_value, ils ne sont pas codés en dur.
"""

from __future__ import annotations

from decimal import Decimal
from typing import List

from asset_ia.aqe.f10.ols import ols
from asset_ia.aqe.f10.series import read_series
from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, NON_CONVERGENCE, AssetError

ADF_SPECS = frozenset({"none", "const", "trend"})
KPSS_SPECS = frozenset({"level", "trend"})


def _observed(values: object, label: str) -> List[Decimal]:
    series = read_series(values, label)
    if any(item is None for item in series):
        raise AssetError(INSUFFICIENT_DATA, "valeurs manquantes : comblement silencieux interdit")
    return [item for item in series if item is not None]


def _int_ge(value: object, label: str, minimum: int = 0) -> int:
    number = int(decimal(value, label))
    if isinstance(value, bool) or Decimal(number) != decimal(value, label):
        raise AssetError(INPUT_INVALID, f"{label} doit être un entier")
    if number < minimum:
        raise AssetError(INPUT_INVALID, f"{label} < {minimum}")
    return number


def adf_statistic(series: List[Decimal], *, specification: str, lags: int) -> dict:
    if specification not in ADF_SPECS:
        raise AssetError(INPUT_INVALID, "spécification ADF : none, const ou trend")
    n = len(series)
    start = 1 + lags
    if n - start <= 0:
        raise AssetError(INSUFFICIENT_DATA, "ADF : série trop courte pour les retards demandés")
    y = []
    x = []
    for t in range(start, n):
        dy = series[t] - series[t - 1]
        row: List[Decimal] = []
        if specification in {"const", "trend"}:
            row.append(Decimal(1))
        if specification == "trend":
            row.append(Decimal(t))
        row.append(series[t - 1])
        for lag in range(1, lags + 1):
            row.append(series[t - lag] - series[t - lag - 1])
        y.append(dy)
        x.append(row)
    if not x[0]:
        x = [[Decimal(0)] for _ in y]
        raise AssetError(INPUT_INVALID, "ADF sans régresseur")
    fitted = ols(y, x)
    gamma_index = 0
    if specification == "const":
        gamma_index = 1
    elif specification == "trend":
        gamma_index = 2
    gamma = fitted["beta"][gamma_index]
    se = fitted["std_error"][gamma_index]
    if se == 0:
        raise AssetError(NON_CONVERGENCE, "ADF : écart-type du coefficient nul")
    statistic = gamma / se
    return {
        "statistic": statistic,
        "gamma": gamma,
        "std_error": se,
        "n": fitted["n"],
        "lags": lags,
        "specification": specification,
    }


def kpss_statistic(series: List[Decimal], *, specification: str, lags: int) -> dict:
    if specification not in KPSS_SPECS:
        raise AssetError(INPUT_INVALID, "spécification KPSS : level ou trend")
    n = len(series)
    if n < 3:
        raise AssetError(INSUFFICIENT_DATA, "KPSS : au moins trois observations")
    if specification == "level":
        mu = sum(series, Decimal(0)) / Decimal(n)
        resid = [item - mu for item in series]
    else:
        t_mean = sum(Decimal(i + 1) for i in range(n)) / Decimal(n)
        y_mean = sum(series, Decimal(0)) / Decimal(n)
        sxx = sum((Decimal(i + 1) - t_mean) ** 2 for i in range(n))
        if sxx == 0:
            raise AssetError(NON_CONVERGENCE, "KPSS : tendance non identifiable")
        sxy = sum((Decimal(i + 1) - t_mean) * (series[i] - y_mean) for i in range(n))
        slope = sxy / sxx
        intercept = y_mean - slope * t_mean
        resid = [series[i] - intercept - slope * Decimal(i + 1) for i in range(n)]
    partial = []
    acc = Decimal(0)
    for item in resid:
        acc += item
        partial.append(acc)
    if lags < 0:
        raise AssetError(INPUT_INVALID, "lags KPSS négatif")
    gamma0 = sum(item ** 2 for item in resid) / Decimal(n)
    long_run = gamma0
    for lag in range(1, lags + 1):
        weight = Decimal(1) - Decimal(lag) / Decimal(lags + 1)
        gamma = sum(resid[t] * resid[t - lag] for t in range(lag, n)) / Decimal(n)
        long_run += Decimal(2) * weight * gamma
    numerator = sum(item ** 2 for item in partial) / (Decimal(n) ** 2)
    if long_run < 0:
        raise AssetError(NON_CONVERGENCE, "KPSS : variance de long terme négative")
    if long_run == 0:
        if numerator != 0:
            raise AssetError(NON_CONVERGENCE, "KPSS : variance de long terme nulle")
        eta = Decimal(0)
    else:
        eta = numerator / long_run
    return {
        "statistic": eta,
        "n": n,
        "lags": lags,
        "specification": specification,
        "long_run_variance": long_run,
    }


def _reject_left(statistic: Decimal, critical: Decimal) -> bool:
    return statistic < critical


def _reject_right(statistic: Decimal, critical: Decimal) -> bool:
    return statistic > critical


def compute_adf(inputs: dict) -> dict:
    specification = require_text(inputs.get("specification"), "specification", ADF_SPECS)
    if inputs.get("critical_value") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "seuil MacKinnon (critical_value) obligatoire, à sourcer")
    critical = decimal(inputs.get("critical_value"), "critical_value")
    lags = _int_ge(inputs.get("lags"), "lags", 0)
    result = adf_statistic(_observed(inputs.get("values"), "values"), specification=specification, lags=lags)
    rejects = _reject_left(result["statistic"], critical)
    return {
        "value": result["statistic"],
        "unit": "1",
        "rejects_unit_root": rejects,
        "critical_value": format(critical, "f"),
        "lags": str(result["lags"]),
        "specification": specification,
        "gamma": format(result["gamma"], "f"),
    }


def compute_kpss(inputs: dict) -> dict:
    specification = require_text(inputs.get("specification"), "specification", KPSS_SPECS)
    if inputs.get("critical_value") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "seuil KPSS (critical_value) obligatoire, à sourcer")
    critical = decimal(inputs.get("critical_value"), "critical_value")
    lags = _int_ge(inputs.get("lags"), "lags", 0)
    result = kpss_statistic(_observed(inputs.get("values"), "values"), specification=specification, lags=lags)
    rejects = _reject_right(result["statistic"], critical)
    return {
        "value": result["statistic"],
        "unit": "1",
        "rejects_stationary": rejects,
        "critical_value": format(critical, "f"),
        "lags": str(result["lags"]),
        "specification": specification,
    }
