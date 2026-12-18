"""Métriques F12.6. Erreur e = y − ŷ (réalisé moins prévu). Décimal uniquement.

Skill score : 1 − MAE_modèle / MAE_baseline. MAPE, sMAPE, MASE, CRPS, pinball
ne sont pas calculés ici : formules ou échantillons insuffisants.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Sequence

from asset_ia.aqe.money import decimal
from asset_ia.errors import INPUT_INVALID, AssetError


def error(actual: object, forecast: object) -> Decimal:
    return decimal(actual, "actual") - decimal(forecast, "forecast")


def mae(actual: object, forecast: object) -> Decimal:
    return abs(error(actual, forecast))


def rmse(actuals: Sequence, forecasts: Sequence) -> Decimal:
    if len(actuals) != len(forecasts) or not actuals:
        raise AssetError(INPUT_INVALID, "RMSE : séries de même longueur non vides")
    total = sum(
        (error(actual, forecast) ** 2 for actual, forecast in zip(actuals, forecasts)),
        Decimal(0),
    )
    return (total / Decimal(len(actuals))).sqrt()


def skill_mae(actual: object, forecast: object, baseline: object) -> Decimal:
    model = mae(actual, forecast)
    reference = mae(actual, baseline)
    if reference == 0:
        raise AssetError(INPUT_INVALID, "skill : MAE de la baseline nulle")
    return Decimal(1) - model / reference


def interval_hit(actual: object, low: object, high: object) -> bool:
    observed = decimal(actual, "actual")
    floor = decimal(low, "low")
    ceiling = decimal(high, "high")
    if floor > ceiling:
        raise AssetError(INPUT_INVALID, "intervalle : low > high")
    return floor <= observed <= ceiling


def compute_skill(inputs: dict) -> dict:
    value = skill_mae(inputs.get("actual"), inputs.get("forecast"), inputs.get("baseline"))
    unit = inputs.get("unit") or "1"
    return {"value": str(value), "unit": unit}


def compute_mae(inputs: dict) -> dict:
    return {"value": str(mae(inputs.get("actual"), inputs.get("forecast"))), "unit": inputs.get("unit") or "1"}


def compute_rmse(inputs: dict) -> dict:
    actuals = inputs.get("actuals") or [inputs.get("actual")]
    forecasts = inputs.get("forecasts") or [inputs.get("forecast")]
    return {"value": str(rmse(actuals, forecasts)), "unit": inputs.get("unit") or "1"}


def compute_interval_hit(inputs: dict) -> dict:
    hit = interval_hit(inputs.get("actual"), inputs.get("low"), inputs.get("high"))
    return {"value": "1" if hit else "0", "unit": "1"}
