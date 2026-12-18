from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.governance import Governance
from asset_ia.governance.federated import federated_search


def _world():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Price elasticity survey",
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
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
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
    return gov, knowledge, library, document


def test_federated_search_stops_at_knowledge_when_it_suffices():
    gov, knowledge, library, document = _world()
    result = federated_search(
        gov,
        actor="investigation",
        text="Price elasticity of demand",
        knowledge=knowledge,
        library=library,
    )
    ids = [hit["object_id"] for hit in result["results"]]
    assert "ck.demand.price_elasticity" in ids
    assert document["document_id"] not in ids
    assert result["coverage"]["modules_queried"] == ["knowledge"]


def test_federated_search_falls_back_to_library():
    gov, knowledge, library, document = _world()
    result = federated_search(
        gov,
        actor="investigation",
        text="survey",
        knowledge=knowledge,
        library=library,
    )
    ids = [hit["object_id"] for hit in result["results"]]
    assert document["document_id"] in ids
    assert "ck.demand.price_elasticity" not in ids
    assert "library" in result["coverage"]["modules_queried"]


def test_federated_search_carries_open_revalidation_alerts():
    gov, knowledge, library, _document = _world()
    register_institutional_sources(gov)
    primary = library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat release",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.federated_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime fédéré",
        title_en="Federated vintage",
        statement="Constante datée pour la recherche fédérée.",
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
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=digest,
    )
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge.scan_expiries(
        actor="surveillance",
        packet_hashes={item["canonical_key"]: digest},
    )
    result = federated_search(
        gov,
        actor="investigation",
        text="millésime fédéré",
        knowledge=knowledge,
        library=library,
    )
    hit = next(row for row in result["results"] if row["object_id"] == item["canonical_key"])
    assert hit["revalidation_alerts"] == [
        {
            "queue_id": hit["revalidation_alerts"][0]["queue_id"],
            "trigger": "expiration",
            "packet_hash": digest,
        }
    ]
    assert "alerte de revalidation ouverte" in hit["warnings"]


def test_federated_search_hides_unauthorized_modules():
    gov, knowledge, library, document = _world()
    pipeline = federated_search(
        gov,
        actor="asset_play_pipeline",
        text="Price elasticity of demand",
        knowledge=knowledge,
        library=library,
    )
    assert pipeline["results"] == []
    adapter = federated_search(
        gov,
        actor="source_adapter",
        text="survey",
        knowledge=knowledge,
        library=library,
    )
    assert adapter["results"] == []
