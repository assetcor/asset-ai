"""Messages typés Investigation. JSON validé. Aucun chiffre en texte libre."""

from __future__ import annotations

from asset_ia.clock import iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.investigation.desk import Investigation
from asset_ia.messages import build_message

SENDERS = frozenset({"investigation"})


def dispatch(desk: Investigation, message: dict) -> dict:
    sender = message["sender"]
    if sender not in SENDERS:
        raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")
    kind = message["message_type"]
    payload = message["payload"]
    if kind == "investigation.plan.create":
        validate("investigation_plan_create.v1.json", payload)
        stored = desk.create_plan(actor=sender, **payload)
        result = {"accepted": True, "controls": ["LB-21"], "object_id": stored["plan_id"]}
    elif kind == "investigation.complete":
        validate("investigation_complete.v1.json", payload)
        stored = desk.complete(
            actor=sender,
            plan_id=payload["plan_id"],
            study=payload["study"],
            relations=payload.get("relations"),
            fiches=payload.get("fiches"),
        )
        result = {"accepted": True, "controls": ["LB-21", "LB-01"], "object_id": stored["study_id"]}
    else:
        raise AssetError(PRECONDITION_FAILED, f"message Investigation non aiguillé : {kind}")
    validate("library_validation_result.v1.json", result)
    now = desk.library.governance.clock.now()
    return build_message(
        message_type="library.validation.result",
        message_id=new_object_id("msg-", now=now),
        task_id=message["task_id"],
        sent_at=iso_utc(now),
        sender="investigation",
        payload=result,
    )
