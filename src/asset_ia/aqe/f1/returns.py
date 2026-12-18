"""Rendements. F1.5. Annualisation, Fisher et change sans raccourci."""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.f1.rates import periods_per_year
from asset_ia.aqe.money import decimal, decimals, require_text
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError


def simple_return(start: Decimal, end: Decimal) -> Decimal:
    if start == 0:
        raise AssetError(OUT_OF_DOMAIN, "prix initial nul")
    return (end - start) / start


def log_return(start: Decimal, end: Decimal) -> Decimal:
    if start <= 0 or end <= 0:
        raise AssetError(OUT_OF_DOMAIN, "log-rendement exige des prix strictement positifs")
    return (end / start).ln()


def geometric_mean(values: list) -> Decimal:
    if not values:
        raise AssetError(INPUT_INVALID, "série vide")
    acc = Decimal(1)
    for item in values:
        acc *= 1 + item
        if acc <= 0:
            raise AssetError(OUT_OF_DOMAIN, "chaînage géométrique hors domaine")
    n = Decimal(len(values))
    return acc ** (Decimal(1) / n) - 1


def fisher(nominal: Decimal, inflation: Decimal) -> Decimal:
    denom = 1 + inflation
    if denom == 0:
        raise AssetError(OUT_OF_DOMAIN, "Fisher : 1+inflation nul")
    return (1 + nominal) / denom - 1


def fx_return(local: Decimal, fx: Decimal) -> Decimal:
    return (1 + local) * (1 + fx) - 1


def annualize(rate: Decimal, periods: int, convention: str) -> Decimal:
    if periods <= 0:
        raise AssetError(INPUT_INVALID, "periods_per_year doit être positif")
    n = Decimal(periods)
    if convention == "linear":
        return rate * n
    if convention == "log":
        return rate * n
    if convention == "compound":
        return (1 + rate) ** n - 1
    raise AssetError(INPUT_INVALID, f"convention d'annualisation inconnue : {convention}")


def compute_simple(inputs: dict) -> dict:
    value = simple_return(decimal(inputs.get("start"), "start"), decimal(inputs.get("end"), "end"))
    return {"value": value, "unit": "1"}


def compute_log(inputs: dict) -> dict:
    value = log_return(decimal(inputs.get("start"), "start"), decimal(inputs.get("end"), "end"))
    return {"value": value, "unit": "1"}


def end_from_log(start: Decimal, log_r: Decimal) -> Decimal:
    if start <= 0:
        raise AssetError(OUT_OF_DOMAIN, "prix initial hors domaine")
    return start * log_r.exp()


def compute_end_from_log(inputs: dict) -> dict:
    value = end_from_log(
        decimal(inputs.get("start"), "start"),
        decimal(inputs.get("log_return"), "log_return"),
    )
    return {"value": value, "unit": inputs.get("unit") or "USD"}


def compute_geometric(inputs: dict) -> dict:
    series = decimals(inputs.get("returns"), "returns")
    return {"value": geometric_mean(series), "unit": "1"}


def compute_fisher(inputs: dict) -> dict:
    value = fisher(decimal(inputs.get("nominal"), "nominal"), decimal(inputs.get("inflation"), "inflation"))
    return {"value": value, "unit": "1", "formula": "(1+n)/(1+pi)-1"}


def compute_fx(inputs: dict) -> dict:
    value = fx_return(decimal(inputs.get("local"), "local"), decimal(inputs.get("fx"), "fx"))
    return {"value": value, "unit": "1", "formula": "(1+r_loc)*(1+r_fx)-1"}


def compute_annualize(inputs: dict) -> dict:
    convention = require_text(inputs.get("convention"), "convention", {"linear", "log", "compound"})
    periods = periods_per_year(inputs)
    rate = decimal(inputs.get("rate"), "rate")
    if convention == "linear" and inputs.get("kind") == "compound":
        raise AssetError(PRECONDITION_FAILED, "moyenne arithmétique refusée pour une projection composée")
    return {
        "value": annualize(rate, periods, convention),
        "unit": "1",
        "periods_per_year": str(periods),
        "convention": convention,
    }
