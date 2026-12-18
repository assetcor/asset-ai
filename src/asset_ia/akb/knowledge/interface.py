"""Messages typés Core Knowledge. JSON validé par schéma."""

from __future__ import annotations

from datetime import date

from asset_ia.akb.knowledge.metrics import snapshot as knowledge_metrics_snapshot
from asset_ia.akb.knowledge.retrieve import get_item, reference_date, search_items
from asset_ia.akb.knowledge.review import decide_matching_packet
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.clock import iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message

PROPOSE_SENDERS = frozenset({"investigation"})
ASSIGN_SENDERS = frozenset({"investigation"})
DECISION_SENDERS = frozenset({"validation"})
READ_SENDERS = frozenset(
    {"investigation", "orchestrator", "validation", "response", "aqe"}
)
METRICS_SENDERS = frozenset({"investigation", "orchestrator", "validation", "surveillance"})
SURVEILLANCE_TICK_SENDERS = frozenset({"orchestrator", "surveillance"})
ALERT_SENDERS = frozenset({"surveillance"})
DEPRECATE_SENDERS = frozenset({"validation"})
CONTEST_SENDERS = frozenset({"validation"})


def _queue_rows_from_records(records: list) -> list:
    rows = [
        {
            "item_id": row["item_id"],
            "queue_id": row["queue_id"],
            "trigger": row["trigger"],
            "packet_hash": row["packet_hash"],
        }
        for row in records
    ]
    rows.sort(key=lambda row: (row["item_id"], row["queue_id"]))
    return rows


def _with_revalidation_queued(result: dict, rows: list) -> dict:
    if rows:
        result["revalidation_queued"] = rows
    return result


def dispatch(knowledge: CoreKnowledge, message: dict) -> dict:
    kind = message["message_type"]
    sender = message["sender"]
    payload = message["payload"]
    if kind == "knowledge.revalidation.alert":
        _require_sender(sender, ALERT_SENDERS)
        validate("knowledge_revalidation_alert.v1.json", payload)
        queue_rows = []
        trigger = payload["trigger"]
        if trigger == "expiration":
            as_of = payload.get("as_of")
            queued = knowledge.scan_expiries(
                actor=sender,
                as_of=None if as_of is None else date.fromisoformat(as_of),
                packet_hashes=payload.get("packet_hashes"),
            )
            queue_rows = _queue_rows_from_records(queued)
            object_id = queued[0]["queue_id"] if queued else None
        elif trigger == "retraction":
            document_id = payload.get("document_id")
            if not document_id:
                raise AssetError(PRECONDITION_FAILED, "document_id obligatoire pour une rétractation")
            flagged = knowledge.flag_retraction(
                actor=sender,
                document_id=document_id,
                packet_hashes=payload.get("packet_hashes"),
            )
            item_ids = {row["item_id"] for row in flagged}
            queue_rows = knowledge.open_queue_rows(item_ids=item_ids, triggers={"retraction"})
            object_id = flagged[0]["item_id"] if flagged else None
        elif trigger == "contradiction":
            relation_id = payload.get("relation_id")
            if not relation_id:
                raise AssetError(PRECONDITION_FAILED, "relation_id obligatoire pour une contradiction")
            flagged = knowledge.flag_contradiction(
                actor=sender,
                relation_id=relation_id,
                packet_hashes=payload.get("packet_hashes"),
            )
            item_ids = {row["item_id"] for row in flagged}
            queue_rows = knowledge.open_queue_rows(item_ids=item_ids, triggers={"contradiction"})
            object_id = flagged[0]["item_id"] if flagged else None
        elif trigger == "source_updated":
            document_id = payload.get("document_id")
            if not document_id:
                raise AssetError(PRECONDITION_FAILED, "document_id obligatoire pour une mise à jour de source")
            queued = knowledge.flag_source_update(
                actor=sender,
                document_id=document_id,
                packet_hashes=payload.get("packet_hashes"),
            )
            queue_rows = _queue_rows_from_records(queued)
            object_id = queued[0]["queue_id"] if queued else None
        elif trigger in {"reference_test_failed", "method_version_changed"}:
            item_id = payload.get("item_id")
            if not item_id:
                raise AssetError(PRECONDITION_FAILED, "item_id obligatoire pour ce déclencheur")
            hashes = payload.get("packet_hashes")
            packet_hash = None
            if isinstance(hashes, dict):
                packet_hash = hashes.get(item_id)
            flagged = knowledge._mark_for_review(
                item_id,
                actor=sender,
                trigger=trigger,
                packet_hash=packet_hash,
            )
            queue_rows = knowledge.open_queue_rows(
                item_ids={item_id},
                triggers={trigger},
            )
            object_id = flagged["item_id"]
        else:
            raise AssetError(
                PRECONDITION_FAILED,
                "dependency_changed naît d'une révision de fiche, pas d'une alerte",
            )
        result = {"accepted": True, "controls": ["T-KN-06", "T-KN-07", "T-KN-15", "T-KN-16"]}
        if object_id:
            result["object_id"] = object_id
        _with_revalidation_queued(result, queue_rows)
        return _reply(knowledge, message, "library.validation.result", result)
    if kind == "knowledge.contest":
        _require_sender(sender, CONTEST_SENDERS)
        validate("knowledge_contest.v1.json", payload)
        stored = knowledge.contest(
            payload["item_id"],
            actor=sender,
            reason=payload["reason"],
            packet_hash=payload["packet_hash"],
        )
        return _reply(
            knowledge,
            message,
            "library.validation.result",
            {"accepted": True, "controls": ["KC-10"], "object_id": stored["item_id"]},
        )
    if kind == "knowledge.deprecate":
        _require_sender(sender, DEPRECATE_SENDERS)
        validate("knowledge_deprecate.v1.json", payload)
        stored = knowledge.deprecate(
            payload["item_id"],
            actor=sender,
            reason=payload.get("reason"),
            replacement=payload.get("replacement"),
            packet_hash=payload["packet_hash"],
        )
        return _reply(
            knowledge,
            message,
            "library.validation.result",
            {"accepted": True, "controls": ["KC-18", "T-KN-09"], "object_id": stored["item_id"]},
        )
    if kind == "knowledge.metrics":
        _require_sender(sender, METRICS_SENDERS)
        validate("knowledge_metrics.v1.json", payload)
        stored = knowledge_metrics_snapshot(knowledge)
        return _reply(
            knowledge,
            message,
            "knowledge.metrics.result",
            stored,
            schema="knowledge_snapshot.v1.json",
        )
    if kind == "knowledge.surveillance.tick":
        _require_sender(sender, SURVEILLANCE_TICK_SENDERS)
        validate("knowledge_surveillance_tick.v1.json", payload)
        from asset_ia.governance.watch import Watch

        Watch(knowledge.governance).run_knowledge_metrics(knowledge)
        stored = knowledge_metrics_snapshot(knowledge)
        return _reply(
            knowledge,
            message,
            "knowledge.surveillance.tick.result",
            stored,
            schema="knowledge_snapshot.v1.json",
        )
    if kind == "knowledge.get":
        _require_sender(sender, READ_SENDERS)
        validate("knowledge_get.v1.json", payload)
        stored = get_item(
            knowledge,
            payload["key"],
            actor=sender,
            version=payload.get("version"),
            as_of=None if payload.get("as_of") is None else reference_date(payload["as_of"]),
        )
        return _reply(
            knowledge,
            message,
            "knowledge.get.result",
            stored,
            schema="knowledge_item_view.v1.json",
        )
    if kind == "knowledge.search":
        _require_sender(sender, READ_SENDERS)
        validate("knowledge_search.v1.json", payload)
        stored = search_items(
            knowledge,
            text=payload["text"],
            actor=sender,
            statuses=payload.get("statuses"),
            types=payload.get("types"),
            languages=payload.get("languages"),
            mode=payload.get("mode") or "fts",
        )
        return _reply(
            knowledge,
            message,
            "knowledge.search.result",
            stored,
            schema="knowledge_search_result.v1.json",
        )
    if kind == "knowledge.propose":
        _require_sender(sender, PROPOSE_SENDERS)
        validate("knowledge_propose.v1.json", payload)
        stored = knowledge.create_item(actor=sender, **payload)
        return _reply(
            knowledge,
            message,
            "library.validation.result",
            {"accepted": True, "controls": ["KC-01", "KC-02", "KC-03"], "object_id": stored["item_id"]},
        )
    if kind == "knowledge.review.assign":
        _require_sender(sender, ASSIGN_SENDERS)
        validate("knowledge_review_assign.v1.json", payload)
        stored = knowledge.submit_review(
            payload["item_id"],
            actor=sender,
            reviewer=payload.get("reviewer") or "validation",
        )
        return _reply(
            knowledge,
            message,
            "library.validation.result",
            {"accepted": True, "controls": ["KC-05", "KC-10"], "object_id": stored["item_id"]},
        )
    if kind == "knowledge.review.decision":
        _require_sender(sender, DECISION_SENDERS)
        validate("knowledge_review_decision.v1.json", payload)
        stored = decide_matching_packet(
            knowledge,
            payload["item_id"],
            actor=sender,
            decision=payload["decision"],
            checklist=payload["checklist"],
            packet_hash=payload["packet_hash"],
            dissent=payload.get("dissent"),
        )
        decision_result = {
            "accepted": True,
            "controls": ["KC-10", "KC-17"],
            "object_id": stored["item_id"],
        }
        closed = stored.get("closed_queue_ids")
        if closed:
            decision_result["closed_queue_ids"] = closed
        return _reply(
            knowledge,
            message,
            "library.validation.result",
            decision_result,
        )
    raise AssetError(PRECONDITION_FAILED, f"message Knowledge non aiguillé : {kind}")


def _require_sender(sender: str, allowed) -> None:
    if sender not in allowed:
        raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")


def _reply(
    knowledge: CoreKnowledge,
    message: dict,
    message_type: str,
    payload: dict,
    schema: str = "library_validation_result.v1.json",
) -> dict:
    now = knowledge.governance.clock.now()
    validate(schema, payload)
    return build_message(
        message_type=message_type,
        message_id=new_object_id("msg-", now=now),
        task_id=message["task_id"],
        sent_at=iso_utc(now),
        sender="knowledge",
        payload=payload,
    )
