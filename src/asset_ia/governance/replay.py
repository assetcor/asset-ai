"""Rejeu d’un manifeste. T-GV-07. GV-15 (versions épinglées), GV-16 (as_of)."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Union

from asset_ia.aqe.f1.returns import log_return
from asset_ia.aqe.money import decimal
from asset_ia.clock import ensure_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.forecasts.btc24h import QUANTILE_PS, QUANTILE_TYPE, RETURN_UNIT, _quantile
from asset_ia.governance.hashing import fingerprint
from asset_ia.ids import require_id


Moment = Union[datetime, str]


def replay_manifest(gov, manifest_id: str) -> dict:
    require_id(manifest_id, "man-")
    record = gov.manifests.get(manifest_id)
    if record is None:
        raise AssetError(PRECONDITION_FAILED, "manifeste inconnu")
    recovered = []
    for item in record["items"]:
        obj = gov.objects.get(item["id"])
        if obj is None:
            raise AssetError(PRECONDITION_FAILED, "objet du manifeste introuvable")
        if obj["version_label"] != item["version"]:
            raise AssetError(PRECONDITION_FAILED, "version non épinglée (GV-15)")
        if obj["module"] != item["module"]:
            raise AssetError(PRECONDITION_FAILED, "module incohérent au rejeu")
        recovered.append({"id": item["id"], "version": item["version"], "module": item["module"]})
        if item.get("hash"):
            recovered[-1]["hash"] = item["hash"]
        object_at(gov, item["id"], record["as_of"])
    return {
        "manifest_id": manifest_id,
        "task_id": record["task_id"],
        "as_of": record["as_of"],
        "items": recovered,
        "models": [dict(item) for item in record["models"]],
        "methods": [dict(item) for item in record["methods"]],
        "skills": [dict(item) for item in record["skills"]],
    }


def object_at(gov, object_id: str, as_of: Moment) -> dict:
    require_id(object_id)
    record = gov.objects.get(object_id)
    if record is None:
        raise AssetError(PRECONDITION_FAILED, "objet inconnu")
    moment = _moment(as_of)
    valid_from = _moment(record["created_at"])
    if valid_from > moment:
        raise AssetError(PRECONDITION_FAILED, "version absente à cette date (GV-16)")
    valid_to = record.get("valid_to")
    if valid_to is not None and _moment(valid_to) <= moment:
        raise AssetError(PRECONDITION_FAILED, "version expirée à cette date (GV-16)")
    return {
        "id": object_id,
        "version": record["version_label"],
        "module": record["module"],
        "valid_from": record["created_at"],
        "valid_to": valid_to,
    }


def replay_forecast(system, forecast_id: str) -> dict:
    require_id(forecast_id, "fc-")
    gov = system.governance
    forecast = gov.forecasts.get(forecast_id)
    if forecast is None:
        raise AssetError(PRECONDITION_FAILED, "prévision inconnue")
    replayed = replay_manifest(gov, forecast["inputs_manifest_id"])
    snap_id = replayed["items"][0]["id"]
    snapshot = system.source_data.get_snapshot(snap_id)
    body = {
        "dataset_id": snapshot["dataset_id"],
        "as_of": snapshot["as_of"],
        "observations": snapshot["observations"],
        "quality": snapshot["quality"],
    }
    if fingerprint(body) != snapshot["content_hash"]:
        raise AssetError(PRECONDITION_FAILED, "instantané altéré (GV-15)")
    prices = [row["value"] for row in snapshot["observations"]]
    returns = [
        str(log_return(decimal(start, "start"), decimal(end, "end")))
        for start, end in zip(prices, prices[1:])
    ]
    task_id = replayed["task_id"]
    as_of = snapshot["as_of"]
    quantiles = {
        p: _quantile(system, task_id=task_id, values=returns, probability=p, as_of=as_of)
        for p in QUANTILE_PS
    }
    prediction = {
        "low": quantiles["0.1"],
        "median": quantiles["0.5"],
        "high": quantiles["0.9"],
        "unit": RETURN_UNIT,
        "quantile_type": QUANTILE_TYPE,
    }
    original = forecast["prediction"]
    match = all(prediction[key] == original[key] for key in prediction)
    if not match:
        raise AssetError(PRECONDITION_FAILED, "résultat différent au rejeu (T-GV-07)")
    return {"prediction": prediction, "match": True, "manifest_id": replayed["manifest_id"]}


def _moment(value: Moment) -> datetime:
    if isinstance(value, datetime):
        return ensure_utc(value)
    if not isinstance(value, str) or not value.endswith("Z"):
        raise AssetError(INPUT_INVALID, "as_of doit être en UTC")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
