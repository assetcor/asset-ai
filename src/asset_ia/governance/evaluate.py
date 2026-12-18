"""Évaluation d'une prévision par l'AQE. S8.3 ; F12.6. GV-42."""

from __future__ import annotations

from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import require_id


def evaluate_forecast(engine, forecast_id: str, *, task_id: str) -> dict:
    gov = engine.governance
    require_id(forecast_id, "fc-")
    forecast = gov.forecasts.get(forecast_id)
    if forecast is None:
        raise AssetError(PRECONDITION_FAILED, "prévision inconnue")
    outcome = gov.outcomes.get(forecast_id)
    if outcome is None:
        raise AssetError(PRECONDITION_FAILED, "observation absente : évaluer après l'échéance")
    observed = outcome["observed"]
    prediction = forecast["prediction"]
    baseline = forecast["baseline"]
    if observed.get("unit") != prediction.get("unit"):
        raise AssetError(INPUT_INVALID, "unité du réalisé distincte de la prévision")
    kind = forecast["prediction_kind"]
    source = outcome.get("data_source") or {}
    snap_id = source.get("snapshot_id")
    payload = {
        "object_id": snap_id or forecast_id,
        "as_of": source.get("as_of") or outcome["observed_at"],
        "actual": observed.get("value"),
        "unit": observed.get("unit"),
        "horizon_hours": forecast["horizon_hours"],
        "due_at": forecast["due_at"],
    }
    if kind == "valeur":
        if baseline.get("unit") not in {None, observed.get("unit")}:
            raise AssetError(INPUT_INVALID, "unité de la baseline distincte")
        payload["forecast"] = prediction.get("value")
        payload["baseline"] = baseline.get("value")
        method_id = "f12.metrics.skill_mae"
    elif kind == "intervalle":
        payload["low"] = prediction.get("low")
        payload["high"] = prediction.get("high")
        method_id = "f12.metrics.interval_hit"
    else:
        raise AssetError(
            OUT_OF_DOMAIN,
            "évaluation F12.6 limitée à valeur et intervalle (pas probabilite/signal)",
        )
    envelope = engine.compute(method_id=method_id, task_id=task_id, inputs=payload)
    gov.record_evaluation(
        forecast_id,
        evaluation=envelope,
        evaluated_with=[{"method_id": method_id, "version": envelope["method_version"]}],
    )
    return envelope


def compare_forecasts(gov: Governance, forecast_ids: list) -> dict:
    if len(forecast_ids) < 2:
        raise AssetError(INPUT_INVALID, "comparaison : au moins deux prévisions")
    rows = []
    for forecast_id in forecast_ids:
        require_id(forecast_id, "fc-")
        forecast = gov.forecasts.get(forecast_id)
        if forecast is None:
            raise AssetError(PRECONDITION_FAILED, "prévision inconnue")
        rows.append(forecast)
    horizon = rows[0]["horizon_hours"]
    due = rows[0]["due_at"]
    for forecast in rows[1:]:
        if forecast["horizon_hours"] != horizon or forecast["due_at"] != due:
            raise AssetError(
                PRECONDITION_FAILED,
                "GV-42 : modèles comparés sur des horizons ou périodes différents",
            )
    return {"horizon_hours": horizon, "due_at": due, "forecast_ids": list(forecast_ids)}
