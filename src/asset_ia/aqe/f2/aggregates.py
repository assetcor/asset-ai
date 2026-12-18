"""Agrégats F2.2. Chaque composante est exigée ; 0 n'est pas un défaut silencieux."""

from __future__ import annotations

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import OUT_OF_DOMAIN, AssetError

AGGREGATES = frozenset({"ebitda", "nopat", "net_debt", "fcff"})


def compute(inputs: dict) -> dict:
    kind = require_text(inputs.get("aggregate"), "aggregate", AGGREGATES)
    if kind == "ebitda":
        value = decimal(inputs.get("operating_profit"), "operating_profit") + decimal(
            inputs.get("depreciation_amortization"), "depreciation_amortization"
        )
    elif kind == "nopat":
        tax = decimal(inputs.get("tax_rate"), "tax_rate")
        if tax < 0 or tax >= 1:
            raise AssetError(OUT_OF_DOMAIN, "taux d'impôt hors [0, 1)")
        value = decimal(inputs.get("ebit"), "ebit") * (1 - tax)
    elif kind == "net_debt":
        value = decimal(inputs.get("total_debt"), "total_debt") - decimal(inputs.get("cash"), "cash")
    else:
        nopat = decimal(inputs.get("nopat"), "nopat")
        da = decimal(inputs.get("depreciation_amortization"), "depreciation_amortization")
        capex = decimal(inputs.get("capex"), "capex")
        nwc = decimal(inputs.get("nwc_change"), "nwc_change")
        value = nopat + da - capex - nwc
    return {
        "value": value,
        "unit": inputs.get("unit") or "1",
        "aggregate": kind,
        "definition": {
            "ebitda": "operating_profit + DA",
            "nopat": "ebit * (1 - tax_rate)",
            "net_debt": "total_debt - cash",
            "fcff": "nopat + DA - capex - nwc_change",
        }[kind],
    }
