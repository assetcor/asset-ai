"""Parcours A — question simple sur un concept. Guide partie 4."""

from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
KEY = "ck.demand.price_elasticity"
QUESTION = "Que mesure l'elasticite-prix de la demande ?"


def _system(*, validate_item: bool = True):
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
        canonical_key=KEY,
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantite demandee a la variation relative du prix.",
        limits="Hypothese de ceteris paribus ; pas une constante universelle.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    if validate_item:
        knowledge.submit_review(item["canonical_key"], actor="investigation")
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
            packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
        )
    return AssetIA(library=library, knowledge=knowledge)


def _ask(system, **payload):
    return system.handle(
        build_message(
            message_type="orchestrator.task.create",
            message_id=new_object_id("msg-", now=system.clock.now()),
            task_id=new_object_id("task-", now=system.clock.now()),
            sent_at="2026-11-18T10:00:00Z",
            sender="interface",
            payload=payload,
        )
    )


def test_empty_question_is_input_invalid():
    system = _system()
    try:
        _ask(system, mode="automatique")
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("tâche vide acceptée")


def test_question_without_key_asks_precision():
    system = _system()
    try:
        _ask(system, mode="automatique", question=QUESTION)
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
    else:
        raise AssertionError("question sans clé classée")


def test_validated_fiche_answers_without_library():
    system = _system()
    reply = _ask(system, mode="automatique", question=QUESTION, key=KEY)
    payload = reply["payload"]
    assert payload["task"]["kind"] == "concept"
    assert payload["task"]["status"] == "answered"
    assert payload["task"]["run_id"].startswith("run-")
    assert payload["decision"] == "knowledge_sufficient"
    assert payload["coverage"]["modules_queried"] == ["knowledge"]
    citation = payload["response"]["citations"][0]
    assert citation["canonical_key"] == KEY
    assert citation["status"] == "validated"
    assert citation["as_fact"] is True
    assert "version" in payload["response"]["html"].lower() or citation["version_label"]
    assert payload["check"]["accepted"] is True
    manifest = system.governance.manifests[payload["manifest_id"]]
    assert manifest["items"][0]["id"] == KEY
    assert manifest["items"][0]["version"] == citation["version_label"]
    actions = [event["action"] for event in system.governance.journal.events]
    assert "knowledge.get" in actions
    assert "manifest.create" in actions
    assert "run.finish" in actions


def test_missing_fiche_searches_library_and_does_not_invent():
    system = _system()
    reply = _ask(
        system,
        mode="automatique",
        question=QUESTION,
        key="ck.demand.missing_concept",
    )
    payload = reply["payload"]
    assert payload["decision"] == "unavailable"
    assert payload["error"]["code"] == INSUFFICIENT_DATA
    assert "library" in payload["coverage"]["modules_queried"]
    assert "connaissance non disponible" in payload["error"]["cause"]


def test_candidate_is_never_shown_as_fact():
    system = _system(validate_item=False)
    reply = _ask(system, mode="automatique", question=QUESTION, key=KEY)
    payload = reply["payload"]
    assert payload["decision"] == "unavailable"
    assert payload["error"]["code"] == INSUFFICIENT_DATA
