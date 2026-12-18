from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.surveillance import expiry_packet_hashes, scan_expiries_with_current_packets
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.governance import Governance


def test_expiry_scan_uses_review_packet_hashes_not_invented_values():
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
        canonical_key="ck.policy.scan_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime scan",
        title_en="Scan vintage",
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
    expected = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert expiry_packet_hashes(knowledge) == {item["canonical_key"]: expected}
    queued = scan_expiries_with_current_packets(knowledge)
    assert queued[0]["trigger"] == "expiration"
    assert queued[0]["packet_hash"] == expected