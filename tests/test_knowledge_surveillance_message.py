from datetime import date, datetime, timezone

import pytest

from asset_ia.akb.knowledge.interface import dispatch
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock, iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message


def _expired_validated_knowledge():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    register_institutional_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    primary = library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.tick_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime tick",
        title_en="Tick vintage",
        statement="Test.",
        limits="Test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=primary["document_id"],
        target_version=primary["current_version_id"],
        role="soutient",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=digest,
    )
    return knowledge, item["canonical_key"]


def test_surveillance_tick_message_journals_and_returns_snapshot():
    knowledge, key = _expired_validated_knowledge()
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.surveillance.tick",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170002",
            sent_at=iso_utc(now),
            sender="orchestrator",
            payload={},
        ),
    )
    assert reply["message_type"] == "knowledge.surveillance.tick.result"
    validate("knowledge_snapshot.v1.json", reply["payload"])
    assert reply["payload"]["revalidation_open"] >= 1
    snapshot_event = next(
        event
        for event in knowledge.governance.journal.events
        if event["action"] == "knowledge.metrics.snapshot"
    )
    assert snapshot_event["details"]["expiration_enqueued"][0]["trigger"] == "expiration"
    assert snapshot_event["details"]["expiration_enqueued"][0]["packet_hash"] == packet_digest(
        review_packet(knowledge, key, actor="validation")
    )


def test_surveillance_tick_refuses_investigation_sender():
    knowledge, _ = _expired_validated_knowledge()
    now = knowledge.governance.clock.now()
    with pytest.raises(AssetError) as error:
        dispatch(
            knowledge,
            build_message(
                message_type="knowledge.surveillance.tick",
                message_id=new_object_id("msg-", now=now),
                task_id="task-202611170003",
                sent_at=iso_utc(now),
                sender="investigation",
                payload={},
            ),
        )
    assert error.value.code == PRECONDITION_FAILED


def test_loop_routes_surveillance_tick():
    knowledge, _ = _expired_validated_knowledge()
    system = AssetIA(knowledge=knowledge)
    now = knowledge.governance.clock.now()
    reply = system.handle(
        build_message(
            message_type="knowledge.surveillance.tick",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170004",
            sent_at=iso_utc(now),
            sender="surveillance",
            payload={},
        )
    )
    assert reply["message_type"] == "knowledge.surveillance.tick.result"
    assert any(
        event["action"] == "task.heartbeat"
        and event["details"]["task"] == "knowledge_revalidation"
        for event in knowledge.governance.journal.events
    )