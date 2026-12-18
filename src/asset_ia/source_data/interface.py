"""Messages typés Source Data. JSON validé. Aucun HTTP."""

from __future__ import annotations

from asset_ia.clock import iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from asset_ia.source_data.store import SourceData

SENDERS = frozenset({"source_data", "orchestrator", "aqe"})


def dispatch(store: SourceData, message: dict) -> dict:
    if message["sender"] not in SENDERS:
        raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")
    payload = message["payload"]
    validate("sourcedata_dataset_request.v1.json", payload)
    if payload.get("snapshot_id") and not payload.get("series_ref"):
        stored = store.get_snapshot(payload["snapshot_id"])
        result = {"accepted": True, "controls": ["T-03", "T-04"], "object_id": stored["snapshot_id"], "snapshot": stored}
    else:
        stored = store.ingest(actor="source_data", **payload)
        result = {
            "accepted": True,
            "controls": ["T-03", "T-04"],
            "object_id": stored["snapshot_id"],
            "snapshot": stored,
        }
    validate("sourcedata_dataset_result.v1.json", result)
    now = store.governance.clock.now()
    return build_message(
        message_type="sourcedata.dataset.result",
        message_id=new_object_id("msg-", now=now),
        task_id=message["task_id"],
        sent_at=iso_utc(now),
        sender="source_data",
        payload=result,
    )
