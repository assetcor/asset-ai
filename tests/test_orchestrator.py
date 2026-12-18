import hashlib
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.orchestrator import classify
from asset_ia.product.hicp_import import DIFFERENTIAL


START = datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)


def _world():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual of demand",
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
    return AssetIA(library=library, knowledge=knowledge), item


def _message(system, payload):
    return build_message(
        message_type="orchestrator.task.create",
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id=new_object_id("task-", now=system.clock.now()),
        sent_at="2026-11-17T21:00:00Z",
        sender="interface",
        payload=payload,
    )


def test_classify_hicp_surveillance_requires_corpus_root():
    assert classify({"pilot_task": "hicp_surveillance", "corpus_root": "/tmp/corpus"}) == (
        "pilot_hicp_surveillance"
    )
    with pytest.raises(AssetError) as error:
        classify({"pilot_task": "hicp_surveillance"})
    assert error.value.code == PRECONDITION_FAILED


def test_orchestrator_hicp_surveillance_rebuilds_and_ticks(tmp_path: Path):
    from asset_ia.contracts import validate

    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    library = ResearchLibrary(governance)
    system = AssetIA(library=library)
    try:
        reply = system.handle(
            _message(
                system,
                {
                    "mode": "automatique",
                    "pilot_task": "hicp_surveillance",
                    "corpus_root": str(tmp_path),
                },
            )
        )
        payload = reply["payload"]
        assert payload["task"]["kind"] == "pilot_hicp_surveillance"
        assert payload["task"]["status"] == "surveilled"
        assert payload["decision"] == "pilot_surveillance"
        assert payload["coverage"]["pilot"] == "hicp"
        assert payload["coverage"]["publishable"] is False
        validate("knowledge_snapshot.v1.json", payload["coverage"]["knowledge_snapshot"])
        assert "review_packets" in payload["coverage"]
        assert payload["coverage"]["review_journal"]["line_count"] == 0
        assert any(
            event["action"] == "knowledge.metrics.snapshot"
            for event in governance.journal.events
        )
        validate("orchestrator_task_status.v1.json", payload)
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_parcours_a_answers_from_validated_fiche():
    from asset_ia.contracts import validate

    system, item = _world()
    reply = system.handle(
        _message(
            system,
            {
                "mode": "automatique",
                "question": "Que mesure l'élasticité-prix de la demande ?",
                "key": "ck.demand.price_elasticity",
            },
        )
    )
    payload = reply["payload"]
    assert payload["task"]["kind"] == "concept"
    assert payload["task"]["status"] == "answered"
    assert payload["decision"] == "knowledge_sufficient"
    assert payload["coverage"]["modules_queried"] == ["knowledge"]
    citation = payload["response"]["citations"][0]
    assert citation["canonical_key"] == item["canonical_key"]
    assert citation["status"] == "validated"
    assert citation["as_fact"] is True
    assert payload["check"]["accepted"] is True
    assert payload["manifest_id"].startswith("man-")
    assert payload["manifest_id"] in system.governance.manifests
    validate("orchestrator_task_status.v1.json", payload)


def test_concept_journey_records_open_revalidation_alerts_in_journal_and_response():
    system, _item = _world()
    register_institutional_sources(system.governance)
    primary = system.library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat release",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    dated = system.knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.orchestrator_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime orchestrateur",
        title_en="Orchestrator vintage",
        statement="Constante datée pour le parcours concept.",
        limits="Test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    system.knowledge.attach_evidence(
        dated["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=primary["document_id"],
        target_version=primary["current_version_id"],
        role="soutient",
    )
    system.knowledge.submit_review(dated["canonical_key"], actor="investigation")
    digest = packet_digest(
        review_packet(system.knowledge, dated["canonical_key"], actor="validation")
    )
    system.knowledge.decide_review(
        dated["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=digest,
    )
    digest = packet_digest(
        review_packet(system.knowledge, dated["canonical_key"], actor="validation")
    )
    system.knowledge.scan_expiries(
        actor="surveillance",
        packet_hashes={dated["canonical_key"]: digest},
    )
    reply = system.handle(
        _message(
            system,
            {
                "mode": "automatique",
                "question": "Quel millésime orchestrateur ?",
                "key": dated["canonical_key"],
            },
        )
    )
    payload = reply["payload"]
    assert payload["decision"] == "knowledge_sufficient"
    citation = payload["response"]["citations"][0]
    assert citation["revalidation_alerts"][0]["trigger"] == "expiration"
    journal = next(
        event
        for event in system.governance.journal.events
        if event["action"] == "knowledge.get" and event["object_id"] == dated["canonical_key"]
    )
    assert journal["details"]["revalidation_alerts"][0]["packet_hash"] == digest


def test_research_framing_returns_federated_results_with_revalidation_alerts():
    from asset_ia.contracts import validate

    system, _item = _world()
    register_institutional_sources(system.governance)
    primary = system.library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat release",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    dated = system.knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.research_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime investigation",
        title_en="Research vintage",
        statement="Constante datée pour le cadrage recherche.",
        limits="Test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    system.knowledge.attach_evidence(
        dated["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=primary["document_id"],
        target_version=primary["current_version_id"],
        role="soutient",
    )
    system.knowledge.submit_review(dated["canonical_key"], actor="investigation")
    first_digest = packet_digest(
        review_packet(system.knowledge, dated["canonical_key"], actor="validation")
    )
    system.knowledge.decide_review(
        dated["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=first_digest,
    )
    digest = packet_digest(
        review_packet(system.knowledge, dated["canonical_key"], actor="validation")
    )
    system.knowledge.scan_expiries(
        actor="surveillance",
        packet_hashes={dated["canonical_key"]: digest},
    )
    reply = system.handle(
        _message(
            system,
            {
                "mode": "premium",
                "parcours": "C",
                "question": "millésime investigation",
            },
        )
    )
    payload = reply["payload"]
    assert payload["task"]["kind"] == "research"
    assert payload["decision"] == "investigation"
    hit = next(row for row in payload["results"] if row["object_id"] == dated["canonical_key"])
    assert hit["revalidation_alerts"][0]["trigger"] == "expiration"
    assert hit["revalidation_alerts"][0]["packet_hash"] == digest
    validate("orchestrator_task_status.v1.json", payload)


def test_question_without_key_asks_for_precision():
    system, _item = _world()
    try:
        system.handle(
            _message(
                system,
                {
                    "mode": "automatique",
                    "question": "Que mesure l'élasticité-prix de la demande ?",
                },
            )
        )
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
        assert "clé" in error.cause.lower()
    else:
        raise AssertionError("question sans clé acceptée")


def test_unknown_concept_stops_without_inventing_knowledge():
    system, _item = _world()
    reply = system.handle(
        _message(
            system,
            {
                "mode": "automatique",
                "question": "Que mesure un concept absent du corpus ?",
                "key": "ck.demand.missing_concept",
            },
        )
    )
    payload = reply["payload"]
    assert payload["task"]["status"] == "unavailable"
    assert payload["decision"] == "unavailable"
    assert payload["error"]["code"] == INSUFFICIENT_DATA
    assert "library" in payload["coverage"]["modules_queried"]


def test_external_model_hits_the_zero_cap():
    system, _item = _world()
    try:
        system.handle(
            _message(
                system,
                {
                    "mode": "premium",
                    "key": "ck.demand.price_elasticity",
                    "model_alias": "mistral-small-4",
                },
            )
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "plafond" in error.cause.lower()
    else:
        raise AssertionError("appel de modèle accepté sous plafond zéro")
