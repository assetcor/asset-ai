"""DCF FCFF. F3.2. Flux fournis, jamais inventés. g < r. Part de VT signalée si seuil fourni."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.f1.npv import gordon, npv, require_timing
from asset_ia.aqe.money import decimal, decimals, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, OUT_OF_DOMAIN, AssetError


def compute(inputs: dict) -> dict:
    timing = require_timing(inputs.get("timing"))
    rate = decimal(inputs.get("rate"), "rate")
    flows = decimals(inputs.get("cashflows"), "cashflows")
    if len(flows) < 1:
        raise AssetError(INSUFFICIENT_DATA, "DCF : au moins un flux")
    terminal = inputs.get("terminal")
    if terminal in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "mode de valeur terminale obligatoire (none ou gordon)")
    terminal = require_text(terminal, "terminal", {"none", "gordon"})
    tv = Decimal(0)
    if terminal == "gordon":
        growth = decimal(inputs.get("growth"), "growth")
        rf = inputs.get("risk_free")
        if rf not in (None, "") and growth >= decimal(rf, "risk_free"):
            raise AssetError(OUT_OF_DOMAIN, "g >= taux sans risque (contrôle F3.2)")
        tv = gordon(flows[-1] * (1 + growth), rate, growth)
    horizon = list(flows)
    horizon[-1] = horizon[-1] + tv
    enterprise = npv(horizon, rate, timing)
    if timing == "t0":
        tv_pv = tv / ((1 + rate) ** (len(flows) - 1)) if len(flows) else tv
    else:
        tv_pv = tv / ((1 + rate) ** len(flows))
    share = None
    warnings = []
    if enterprise == 0:
        raise AssetError(OUT_OF_DOMAIN, "DCF : valeur d'entreprise nulle, part de VT indéfinie")
    if tv != 0:
        share = tv_pv / enterprise
        if inputs.get("tv_share_alert") in (None, ""):
            warnings.append("seuil de part de VT non sourcé : alerte non calculée (V-AR-03)")
        else:
            limit = decimal(inputs.get("tv_share_alert"), "tv_share_alert")
            if share > limit:
                warnings.append("part de la valeur terminale supérieure au seuil fourni")
    payload = {
        "value": enterprise,
        "unit": inputs.get("unit") or "1",
        "terminal": terminal,
        "terminal_value": format(tv, "f"),
        "terminal_value_pv": format(tv_pv, "f"),
        "timing": timing,
        "warnings": warnings,
    }
    if share is not None:
        payload["tv_share"] = format(share, "f")
    return payload
