"""Statistique descriptive. F10.1. Moyenne jamais seule sur une série asymétrique."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.f10.quantile import quantile, require_type
from asset_ia.aqe.f10.series import observed, read_series
from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import INPUT_INVALID, AssetError


def mean(sample: list) -> Decimal:
    return sum(sample, Decimal(0)) / Decimal(len(sample))


def variance(sample: list, *, unbiased: bool = True) -> Decimal:
    if unbiased and len(sample) < 2:
        raise AssetError(INPUT_INVALID, "variance : au moins deux observations")
    mu = mean(sample)
    denom = Decimal(len(sample) - (1 if unbiased else 0))
    return sum((item - mu) ** 2 for item in sample) / denom


def mad(sample: list) -> Decimal:
    med = quantile(sample, Decimal("0.5"), 7)
    deviations = [abs(item - med) for item in sample]
    return quantile(deviations, Decimal("0.5"), 7)


def iqr(sample: list, qtype: int) -> Decimal:
    return quantile(sample, Decimal("0.75"), qtype) - quantile(sample, Decimal("0.25"), qtype)


def _central_moment(sample: list, order: int, mu: Decimal) -> Decimal:
    n = Decimal(len(sample))
    return sum((item - mu) ** order for item in sample) / n


def skewness(sample: list) -> Decimal:
    if len(sample) < 3:
        raise AssetError(INPUT_INVALID, "asymétrie : au moins trois observations")
    mu = mean(sample)
    m2 = _central_moment(sample, 2, mu)
    if m2 == 0:
        raise AssetError(INPUT_INVALID, "asymétrie : variance nulle")
    m3 = _central_moment(sample, 3, mu)
    return m3 / (m2 ** Decimal("1.5"))


def excess_kurtosis(sample: list) -> Decimal:
    if len(sample) < 4:
        raise AssetError(INPUT_INVALID, "kurtosis : au moins quatre observations")
    mu = mean(sample)
    m2 = _central_moment(sample, 2, mu)
    if m2 == 0:
        raise AssetError(INPUT_INVALID, "kurtosis : variance nulle")
    m4 = _central_moment(sample, 4, mu)
    return m4 / (m2 ** 2) - Decimal(3)


def compute(inputs: dict) -> dict:
    policy = require_text(inputs.get("missing_policy"), "missing_policy", {"refuse", "drop"})
    series = read_series(inputs.get("values"))
    sample, missing = observed(series, policy)
    qtype = require_type(inputs.get("quantile_type"))
    p = decimal(inputs.get("probability") or "0.5", "probability")
    q = quantile(sample, p, qtype)
    mu = mean(sample)
    payload = {
        "value": q,
        "unit": inputs.get("unit") or "1",
        "n": str(len(sample)),
        "missing": str(missing),
        "missing_policy": policy,
        "mean": format(mu, "f"),
        "median": format(quantile(sample, Decimal("0.5"), qtype), "f"),
        "quantile_type": str(qtype),
        "probability": format(p, "f"),
    }
    if len(sample) >= 2:
        var = variance(sample)
        payload["variance"] = format(var, "f")
        payload["std"] = format(var.sqrt(), "f")
        payload["mad"] = format(mad(sample), "f")
        payload["iqr"] = format(iqr(sample, qtype), "f")
    if len(sample) >= 3:
        try:
            payload["skewness"] = format(skewness(sample), "f")
        except AssetError:
            payload["skewness"] = "undefined"
    if len(sample) >= 4:
        try:
            payload["excess_kurtosis"] = format(excess_kurtosis(sample), "f")
        except AssetError:
            payload["excess_kurtosis"] = "undefined"
    return payload


def compute_share_positive(inputs: dict) -> dict:
    policy = require_text(inputs.get("missing_policy"), "missing_policy", {"refuse", "drop"})
    series = read_series(inputs.get("values"))
    sample, missing = observed(series, policy)
    positives = sum(1 for item in sample if item > 0)
    share = Decimal(positives) / Decimal(len(sample))
    return {
        "value": share,
        "unit": "1",
        "n": str(len(sample)),
        "positives": str(positives),
        "missing": str(missing),
        "missing_policy": policy,
    }
