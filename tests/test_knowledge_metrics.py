from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.interface import dispatch
from asset_ia.contracts import validate
from asset_ia.akb.knowledge.metrics import snapshot
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.clock import iso_utc
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message


def test_snapshot_counts_backlog_from_store():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    first = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Définition de test.",
    )
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.income_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-revenu",
        title_en="Income elasticity",
        statement="Autre définition de test.",
    )
    knowledge.attach_evidence(
        first["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.submit_review(first["canonical_key"], actor="investigation")
    knowledge.decide_review(
        first["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, first["canonical_key"], actor="validation")),
    )
    report = snapshot(knowledge)
    assert report["counts"]["validated"] == 1
    assert report["counts"]["candidate"] == 1
    assert report["review_backlog"] == 1
    assert report["revalidation_open"] == 0
    assert report["revalidation_queue"] == []
    assert report["contested_share"]["expected"] == 2
    assert report["contested_share"]["found"] == 0
    assert report["contested_share"]["share"] == "0"
    validate("knowledge_snapshot.v1.json", report)


def test_snapshot_lists_open_revalidation_queue_rows():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Définition de test.",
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
    first_digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=first_digest,
    )
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=digest,
    )
    stored_hash = next(
        row["packet_hash"]
        for row in knowledge.queue.values()
        if row["item_id"] == item["canonical_key"]
    )
    report = snapshot(knowledge)
    assert report["revalidation_open"] == 1
    assert len(report["revalidation_queue"]) == 1
    row = report["revalidation_queue"][0]
    assert row["item_id"] == item["canonical_key"]
    assert row["trigger"] == "reference_test_failed"
    assert row["packet_hash"] == stored_hash
    validate("knowledge_snapshot.v1.json", report)


def test_knowledge_metrics_message_returns_validated_snapshot():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Définition de test.",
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
    first_digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=first_digest,
    )
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="method_version_changed",
        packet_hash=digest,
    )
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.metrics",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="orchestrator",
            payload={},
        ),
    )
    assert reply["message_type"] == "knowledge.metrics.result"
    assert reply["payload"]["revalidation_open"] == 1
    assert reply["payload"]["revalidation_queue"][0]["trigger"] == "method_version_changed"
    validate("knowledge_snapshot.v1.json", reply["payload"])


def test_snapshot_empty_store_is_insufficient():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    knowledge = CoreKnowledge(gov)
    try:
        snapshot(knowledge)
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
    else:
        raise AssertionError("snapshot vide accepté")
