"""Messages du journal de prévisions. Guide S8.1–S8.2 ; M4 11. GC-12, GC-13."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from asset_ia.clock import iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from asset_ia.source_data.store import FORBIDDEN_TREATMENTS, SourceData

SENDERS = frozenset({"aqe", "source_data"})


def dispatch(gov: Governance, message: dict, source_data: Optional[SourceData] = None) -> dict:
    sender = message["sender"]
    if sender not in SENDERS:
        raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")
    kind = message["message_type"]
    payload = message["payload"]
    if kind == "gov.forecast.record":
        return _record(gov, message, sender, payload)
    if kind == "gov.forecast.outcome":
        return _outcome(gov, message, sender, payload, source_data)
    raise AssetError(PRECONDITION_FAILED, f"message prévision non aiguillé : {kind}")


def _record(gov: Governance, message: dict, sender: str, payload: dict) -> dict:
    validate("gov_forecast_record.v1.json", payload)
    if "made_at" in payload:
        raise AssetError(PRECONDITION_FAILED, "made_at est posé par le serveur")
    forecast_id = gov.record_forecast(
        actor=sender,
        target=payload["target"],
        variable_definition=payload["variable_definition"],
        horizon_hours=payload["horizon_hours"],
        due_at=_due(payload["due_at"]),
        prediction_kind=payload["prediction_kind"],
        prediction=payload["prediction"],
        baseline=payload["baseline"],
        method_refs=payload["method_refs"],
        inputs_manifest_id=payload["inputs_manifest_id"],
        model_info=payload["model_info"],
        limits=payload["limits"],
        created_by=payload["created_by"],
    )
    gov.verify_forecasts()
    return _reply(gov, message, forecast_id, ["GC-12", "T-GV-08", "T-GV-09"])


def _outcome(
    gov: Governance,
    message: dict,
    sender: str,
    payload: dict,
    source_data: Optional[SourceData],
) -> dict:
    validate("gov_forecast_outcome.v1.json", payload)
    data_source = dict(payload["data_source"])
    snapshot_id = data_source.get("snapshot_id")
    if not snapshot_id:
        raise AssetError(
            PRECONDITION_FAILED,
            "observation sans instantané Source Data (Guide 5.11)",
        )
    if source_data is None:
        raise AssetError(PRECONDITION_FAILED, "Source Data non attaché")
    snapshot = source_data.get_snapshot(snapshot_id)
    treatments = (snapshot.get("quality") or {}).get("treatments") or []
    if any(item in FORBIDDEN_TREATMENTS for item in treatments):
        raise AssetError(PRECONDITION_FAILED, "série reconstituée refusée (GV-39)")
    if snapshot["as_of"] != data_source.get("as_of"):
        raise AssetError(PRECONDITION_FAILED, "as_of distinct de l'instantané")
    if snapshot["source_id"] != data_source.get("source"):
        raise AssetError(PRECONDITION_FAILED, "source distincte de l'instantané")
    data_source["hash"] = snapshot["content_hash"]
    outcome = gov.record_outcome(
        actor=sender,
        forecast_id=payload["forecast_id"],
        observed_at=_due(payload["observed_at"]),
        observed=payload["observed"],
        data_source=data_source,
    )
    return _reply(gov, message, outcome["forecast_id"], ["GC-13", "T-GV-10"])


def _reply(gov: Governance, message: dict, object_id: str, controls: list) -> dict:
    result = {"accepted": True, "controls": controls, "object_id": object_id}
    validate("library_validation_result.v1.json", result)
    now = gov.clock.now()
    return build_message(
        message_type="library.validation.result",
        message_id=new_object_id("msg-", now=now),
        task_id=message["task_id"],
        sent_at=iso_utc(now),
        sender="orchestrator",
        payload=result,
    )


def _due(value: object) -> datetime:
    if isinstance(value, datetime):
        return value
    if not isinstance(value, str) or not value.endswith("Z"):
        raise AssetError(PRECONDITION_FAILED, "due_at doit être en UTC")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
