from datetime import date, datetime, timedelta, timezone

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.governance.watch import Watch
from asset_ia.loop import AssetIA

START = datetime(2026, 11, 16, 12, 0, tzinfo=timezone.utc)


def test_tgv12_stopped_task_raises_a_missing_heartbeat():
    gov = Governance(Clock(START))
    watch = Watch(gov, schedules={"source_health": timedelta(days=1)})
    watch.beat("source_health", items_processed=3, note="ok")
    assert watch.missing() == []
    gov.clock.advance(timedelta(days=2))
    alerts = watch.raise_missing_alerts()
    assert alerts[0]["task"] == "source_health"
    assert any(event["action"] == "alert.missing_heartbeat" for event in gov.journal.events)


def test_hash_chain_task_beats_after_a_successful_verify():
    gov = Governance(Clock(START))
    watch = Watch(gov)
    watch.run_hash_chain_verify()
    assert "hash_chain_verify" not in watch.missing()


def test_knowledge_surveillance_journals_snapshot_and_open_queue_alert():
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
    system = AssetIA(library=library, knowledge=knowledge)
    system.run_knowledge_surveillance()
    snapshot_event = next(
        event for event in gov.journal.events if event["action"] == "knowledge.metrics.snapshot"
    )
    assert snapshot_event["details"]["revalidation_open"] == 1
    assert snapshot_event["details"]["revalidation_queue"][0]["trigger"] == "reference_test_failed"
    assert snapshot_event["details"]["revalidation_queue"][0]["packet_hash"]
    assert any(event["action"] == "alert.knowledge_revalidation_open" for event in gov.journal.events)
    assert "knowledge_revalidation" not in system.watch.missing()


def test_surveillance_scans_expiry_with_current_review_packet_hashes():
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
        canonical_key="ck.policy.watch_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime surveillance",
        title_en="Watch vintage",
        statement="Constante datée pour le scan automatique.",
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
    first_digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=first_digest,
    )
    system = AssetIA(library=library, knowledge=knowledge)
    system.run_knowledge_surveillance()
    snapshot_event = next(
        event for event in gov.journal.events if event["action"] == "knowledge.metrics.snapshot"
    )
    assert snapshot_event["details"]["expiration_enqueued"][0]["trigger"] == "expiration"
    assert snapshot_event["details"]["expiration_enqueued"][0]["packet_hash"] == packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    assert snapshot_event["details"]["revalidation_open"] >= 1


def test_broken_hash_chain_journals_critical_alert():
    gov = Governance(Clock(START))
    watch = Watch(gov)
    gov.journal.append(actor="orchestrator", action="probe", details={"n": "1"})
    gov.journal._events[-1]["details"] = {"n": "2"}
    try:
        watch.run_hash_chain_verify()
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("journal altéré accepté")
    assert gov.incidents[0]["kind"] == "journal_broken"
    assert gov.writes_halted is True
