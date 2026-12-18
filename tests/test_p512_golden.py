"""Partie 5.12 — tests de référence partagés. Guide 5.8 et 5.12."""

from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.golden import CASE_PREFIX, case_hash, run_declared, run_shared
from asset_ia.aqe.registry import default_registry
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
GOLDEN = "aqe/tests/golden/aqe.placeholder.identity.json"
MISMATCH = "aqe/tests/golden/aqe.placeholder.identity.mismatch.json"
METHOD = "aqe.placeholder.identity"
KEY = "ck.aqe.placeholder_identity"


def _world(*, golden_path=GOLDEN):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Identity manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    digest = case_hash(Path(golden_path))
    item = knowledge.create_item(
        actor="investigation",
        canonical_key=KEY,
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Identité de test",
        title_en="Test identity",
        statement="Renvoie l'entrée sans la transformer.",
        limits="Méthode de test, pas un calcul économique.",
        type_payload={
            "method_id": METHOD,
            "method_version": "0.1",
            "golden_tests": [{"path": golden_path, "hash": digest}],
        },
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="calcul",
    )
    return knowledge, item


def test_golden_file_lives_under_aqe_tests():
    path = Path(GOLDEN)
    assert str(path).startswith(CASE_PREFIX)
    assert path.is_file()
    assert case_hash(path)


def test_shared_run_matches_identity_fixture():
    knowledge, _item = _world()
    engine = Engine(
        knowledge.governance,
        knowledge=knowledge,
        registry=default_registry().clone(),
    )
    report = run_shared(engine, METHOD)
    assert report[0]["passed"] is True
    assert engine.registry.get(METHOD).implementation_status == "verifie"


def test_failed_shared_test_marks_method_and_fiche():
    knowledge, item = _world()
    engine = Engine(
        knowledge.governance,
        knowledge=knowledge,
        registry=default_registry().clone(),
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    broken = {
        "method_id": METHOD,
        "task_id": "task-0041",
        "inputs": {
            "object_id": "doc-2026-000123",
            "version": "1",
            "as_of": "2026-11-16T00:00:00Z",
            "value": "1.25",
            "unit": "1",
        },
        "expected": {"value": "9.99", "unit": "1"},
    }
    report = run_shared(engine, METHOD, cases=[broken], knowledge=knowledge)
    assert report[0]["passed"] is False
    assert engine.registry.get(METHOD).implementation_status == "implemente"
    assert knowledge.items[KEY]["status"] == "under_review"
    assert any(row["trigger"] == "reference_test_failed" for row in knowledge.queue.values())


def test_hash_mismatch_is_refused():
    knowledge, item = _world()
    version = knowledge.versions[item["current_version_id"]]
    version["type_payload"]["golden_tests"][0]["hash"] = "0" * 64
    engine = Engine(knowledge.governance, knowledge=knowledge)
    try:
        run_declared(engine, knowledge, KEY)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("empreinte divergente acceptée")


def test_validation_blocked_when_shared_test_fails():
    knowledge, item = _world(golden_path=MISMATCH)
    knowledge.aqe_registry = default_registry().clone()
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("fiche validée malgré un cas de référence faux")
    assert knowledge.items[KEY]["status"] == "under_review"


def test_validation_requires_passing_declared_golden():
    knowledge, item = _world()
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    decided = knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    assert decided["status"] == "validated"
