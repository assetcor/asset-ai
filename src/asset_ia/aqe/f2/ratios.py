"""Ratios F2.3–2.5. Dénominateur nul ou négatif : OUT_OF_DOMAIN."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import OUT_OF_DOMAIN, AssetError

RATIOS = {
    "roe": ("net_income", "equity"),
    "roa": ("net_income", "assets"),
    "roce": ("ebit", "capital_employed"),
    "roic": ("nopat", "invested_capital"),
    "gross_margin": ("gross_profit", "sales"),
    "operating_margin": ("operating_profit", "sales"),
    "current": ("current_assets", "current_liabilities"),
    "quick": ("current_assets_less_inventory", "current_liabilities"),
    "cash": ("cash", "current_liabilities"),
    "debt_equity": ("debt", "equity"),
    "net_debt_ebitda": ("net_debt", "ebitda"),
    "interest_cover": ("ebit", "interest"),
}


def _ratio(num: Decimal, den: Decimal, label: str) -> Decimal:
    if den == 0:
        raise AssetError(OUT_OF_DOMAIN, f"{label} : dénominateur nul")
    if den < 0:
        raise AssetError(OUT_OF_DOMAIN, f"{label} : dénominateur négatif")
    return num / den


def compute(inputs: dict) -> dict:
    kind = require_text(inputs.get("ratio"), "ratio", RATIOS)
    num_key, den_key = RATIOS[kind]
    value = _ratio(decimal(inputs.get(num_key), num_key), decimal(inputs.get(den_key), den_key), kind)
    return {
        "value": value,
        "unit": "1",
        "ratio": kind,
        "ifrs16": inputs.get("ifrs16") or "unspecified",
    }


def compute_dupont(inputs: dict) -> dict:
    margin = _ratio(decimal(inputs.get("net_income"), "net_income"), decimal(inputs.get("sales"), "sales"), "npm")
    turnover = _ratio(decimal(inputs.get("sales"), "sales"), decimal(inputs.get("assets"), "assets"), "ato")
    leverage = _ratio(decimal(inputs.get("assets"), "assets"), decimal(inputs.get("equity"), "equity"), "em")
    roe = margin * turnover * leverage
    return {
        "value": roe,
        "unit": "1",
        "npm": format(margin, "f"),
        "ato": format(turnover, "f"),
        "em": format(leverage, "f"),
        "identity": "ROE = NPM × ATO × EM",
    }
