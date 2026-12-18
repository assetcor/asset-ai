"""S7.6 — registre de schémas : tout message invalide est refusé (GV-14)."""

import pytest

from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.knowledge.vocab import STATUSES
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.contracts import load_json
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import (
    accept,
    assert_payload_catalog_aligned,
    build_message,
    catalog_extras,
    guide_6_3_types,
    payload_schema,
)
from asset_ia.vocabularies import axis_values


START = datetime(2026, 11, 18, 9, 0, tzinfo=timezone.utc)


def _envelope(**overrides):
    message = {
        "message_type": "knowledge.get",
        "schema_version": "1",
        "message_id": "msg-20261118-090000",
        "task_id": "task-7601",
        "sent_at": "2026-11-18T09:00:00Z",
        "sender": "orchestrator",
        "payload": {"key": "ck.demand.price_elasticity"},
    }
    message.update(overrides)
    return message


def test_catalog_covers_guide_63_and_is_aligned():
    assert_payload_catalog_aligned()
    types = set(load_json("message_types.v1.json")["types"])
    for kind in guide_6_3_types() | catalog_extras():
        assert kind in types
        assert payload_schema(kind).endswith(".v1.json")


def test_invalid_payload_is_refused_at_build():
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="knowledge.get",
            message_id="msg-20261118-090000",
            task_id="task-7601",
            sent_at="2026-11-18T09:00:00Z",
            sender="orchestrator",
            payload={},
        )
    assert caught.value.code == INPUT_INVALID


def test_accept_refuses_unknown_field_on_known_type():
    with pytest.raises(AssetError) as caught:
        accept(_envelope(payload={"key": "ck.demand.price_elasticity", "invented": True}))
    assert caught.value.code == INPUT_INVALID


def test_handle_refuses_invalid_incoming_message():
    system = AssetIA(Clock(START))
    with pytest.raises(AssetError) as caught:
        system.handle(
            {
                "message_type": "aqe.compute.request",
                "schema_version": "1",
                "message_id": "msg-20261118-090000",
                "task_id": "task-7601",
                "sent_at": "2026-11-18T09:00:00Z",
                "sender": "interface",
                "payload": {"method_id": "aqe.placeholder.identity"},
            }
        )
    assert caught.value.code == INPUT_INVALID


def test_gv14_etabli_is_not_a_knowledge_status():
    assert "établi" not in axis_values("knowledge.status")
    assert "validated" not in axis_values("aqe.confidence_status")
    assert "eleve" not in STATUSES
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="knowledge.search",
            message_id="msg-20261118-090000",
            task_id="task-7601",
            sent_at="2026-11-18T09:00:00Z",
            sender="orchestrator",
            payload={"text": "élasticité", "statuses": ["établi"]},
        )
    assert caught.value.code == INPUT_INVALID


def test_knowledge_contest_is_in_the_catalog_and_wired():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual of contest",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.s76.contest",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Fiche de contestation",
        title_en="Contest fixture",
        statement="Énoncé de test S7.6.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    system = AssetIA(knowledge=knowledge)
    incoming = build_message(
        message_type="knowledge.contest",
        message_id=new_object_id("msg-", now=START),
        task_id=new_object_id("task-", now=START),
        sent_at="2026-11-18T09:00:00Z",
        sender="validation",
        payload={
            "item_id": item["canonical_key"],
            "reason": "preuve contraire datée",
            "packet_hash": packet_digest(
                review_packet(knowledge, item["canonical_key"], actor="validation")
            ),
        },
    )
    reply = system.handle(incoming)
    assert reply["message_type"] == "library.validation.result"
    assert reply["payload"]["accepted"] is True
    assert knowledge.items[item["canonical_key"]]["status"] == "contested"
