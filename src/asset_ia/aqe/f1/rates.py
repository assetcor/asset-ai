"""Conversions de taux. F1.1, F1-P06. Composition et périodicité explicites."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, OUT_OF_DOMAIN, AssetError

KINDS = frozenset({"simple", "compound", "continuous", "nominal"})
ANNUALIZATION = {"actions": 252, "crypto": 365}


def _exp(value: Decimal) -> Decimal:
    return value.exp()


def _ln(value: Decimal) -> Decimal:
    if value <= 0:
        raise AssetError(OUT_OF_DOMAIN, "logarithme hors domaine")
    return value.ln()


def convert(rate: Decimal, source: str, target: str, *, periods: Decimal | None) -> Decimal:
    if source == target and source != "nominal":
        return rate
    effective = _to_effective(rate, source, periods)
    return _from_effective(effective, target, periods)


def _to_effective(rate: Decimal, kind: str, periods: Decimal | None) -> Decimal:
    if kind == "compound":
        return rate
    if kind == "simple":
        return rate
    if kind == "continuous":
        return _exp(rate) - 1
    if kind == "nominal":
        if periods is None or periods <= 0:
            raise AssetError(AMBIGUOUS_INPUT, "périodicité du taux nominal non précisée")
        return (1 + rate / periods) ** periods - 1
    raise AssetError(INPUT_INVALID, f"composition inconnue : {kind}")


def _from_effective(rate: Decimal, kind: str, periods: Decimal | None) -> Decimal:
    if kind in {"compound", "simple"}:
        return rate
    if kind == "continuous":
        return _ln(1 + rate)
    if kind == "nominal":
        if periods is None or periods <= 0:
            raise AssetError(AMBIGUOUS_INPUT, "périodicité du taux nominal non précisée")
        return periods * ((1 + rate) ** (Decimal(1) / periods) - 1)
    raise AssetError(INPUT_INVALID, f"composition inconnue : {kind}")


def periods_per_year(inputs: dict) -> int:
    if "periods_per_year" in inputs and "asset_class" in inputs:
        table = ANNUALIZATION.get(str(inputs["asset_class"]))
        given = int(decimal(inputs["periods_per_year"], "periods_per_year"))
        if table is not None and table != given:
            raise AssetError(AMBIGUOUS_INPUT, "périodicité et classe d'actifs incohérentes")
        return given
    if "periods_per_year" in inputs:
        value = int(decimal(inputs["periods_per_year"], "periods_per_year"))
        if value <= 0:
            raise AssetError(INPUT_INVALID, "periods_per_year doit être positif")
        return value
    asset_class = inputs.get("asset_class")
    if asset_class in ANNUALIZATION:
        return ANNUALIZATION[asset_class]
    raise AssetError(AMBIGUOUS_INPUT, "périodicité d'annualisation non précisée")


def discount_factor(rate: Decimal, time: Decimal, kind: str) -> Decimal:
    if time < 0:
        raise AssetError(INPUT_INVALID, "l'horizon ne peut pas être négatif")
    if kind == "simple":
        denom = 1 + rate * time
        if denom == 0:
            raise AssetError(OUT_OF_DOMAIN, "facteur d'actualisation indéfini")
        return 1 / denom
    if kind == "compound":
        if rate <= -1:
            raise AssetError(OUT_OF_DOMAIN, "taux composé hors domaine")
        return 1 / ((1 + rate) ** time)
    if kind == "continuous":
        return _exp(-rate * time)
    raise AssetError(INPUT_INVALID, f"composition inconnue : {kind}")


def compute_convert(inputs: dict) -> dict:
    source = require_text(inputs.get("from_kind"), "from_kind", KINDS)
    target = require_text(inputs.get("to_kind"), "to_kind", KINDS)
    periods = None
    if "periods" in inputs:
        periods = decimal(inputs["periods"], "periods")
    rate = decimal(inputs.get("rate"), "rate")
    value = convert(rate, source, target, periods=periods)
    return {"value": value, "unit": "1", "from_kind": source, "to_kind": target}


def compute_discount(inputs: dict) -> dict:
    kind = require_text(inputs.get("compounding"), "compounding", {"simple", "compound", "continuous"})
    rate = decimal(inputs.get("rate"), "rate")
    time = decimal(inputs.get("time"), "time")
    return {"value": discount_factor(rate, time, kind), "unit": "1", "compounding": kind}


def compute_annualization(inputs: dict) -> dict:
    periods = periods_per_year(inputs)
    return {"value": Decimal(periods), "unit": "1", "table": "F1.1"}
