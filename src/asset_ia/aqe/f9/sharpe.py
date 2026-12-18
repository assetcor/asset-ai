"""Ratio de Sharpe. F9.6. (R_p − r_f) / σ. σ nul : hors domaine.

L'annualisation n'est pas improvisée : already_annualized ou periods_per_year.
"""

from __future__ import annotations

from asset_ia.aqe.f10.describe import mean, variance
from asset_ia.aqe.f10.series import observed, read_series
from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, OUT_OF_DOMAIN, AssetError


def _require_annualized(inputs: dict) -> None:
    if inputs.get("already_annualized") is True:
        return
    if inputs.get("periods_per_year") in (None, ""):
        raise AssetError(
            AMBIGUOUS_INPUT,
            "annualisation non précisée (already_annualized ou periods_per_year)",
        )
    periods = int(decimal(inputs.get("periods_per_year"), "periods_per_year"))
    if periods <= 0:
        raise AssetError(INPUT_INVALID, "periods_per_year doit être positif")


def compute(inputs: dict) -> dict:
    rf = decimal(inputs.get("risk_free"), "risk_free")
    _require_annualized(inputs)
    if inputs.get("returns") not in (None, ""):
        policy = require_text(inputs.get("missing_policy"), "missing_policy", {"refuse", "drop"})
        sample, _missing = observed(read_series(inputs.get("returns"), "returns"), policy)
        if len(sample) < 2:
            raise AssetError(INSUFFICIENT_DATA, "Sharpe : au moins deux rendements")
        rp = mean(sample)
        sigma = variance(sample).sqrt()
    else:
        rp = decimal(inputs.get("portfolio_return"), "portfolio_return")
        sigma = decimal(inputs.get("sigma"), "sigma")
    if sigma <= 0:
        raise AssetError(OUT_OF_DOMAIN, "Sharpe : sigma nul ou négatif")
    return {
        "value": (rp - rf) / sigma,
        "unit": "1",
        "portfolio_return": format(rp, "f"),
        "sigma": format(sigma, "f"),
        "risk_free": format(rf, "f"),
    }
