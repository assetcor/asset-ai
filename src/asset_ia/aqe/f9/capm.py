"""CAPM. F9.3. E[r] = r_f + β × ERP. La prime n'est pas une constante interne."""

from __future__ import annotations

from asset_ia.aqe.money import decimal


def expected_return(rf, beta, erp):
    return rf + beta * erp


def compute(inputs: dict) -> dict:
    rf = decimal(inputs.get("risk_free"), "risk_free")
    beta = decimal(inputs.get("beta"), "beta")
    erp = decimal(inputs.get("equity_risk_premium"), "equity_risk_premium")
    value = expected_return(rf, beta, erp)
    return {
        "value": value,
        "unit": "1",
        "formula": "rf + beta * erp",
        "risk_free": format(rf, "f"),
        "beta": format(beta, "f"),
        "equity_risk_premium": format(erp, "f"),
        "sensitivity_beta": format(erp, "f"),
    }
