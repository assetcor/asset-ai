"""Partie 5.4 — lecture des fiches candidates avant filtrage."""

from datetime import date, datetime, timezone

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.pipeline import plan
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED
from asset_ia.governance import Governance
from asset_ia.validation.check import run_check


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
ARC = "ck.aqe.f13_elasticity_arc"
IV = "ck.aqe.f13_elasticity_iv"


def _world():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Notes on elasticity identification",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    return knowledge, document


def _prove(knowledge, item, document):
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="calcul",
    )


def _fiche(knowledge, document, *, key, method_id, statement, **payload):
    fields = {"method_id": method_id, "method_version": "0.1"}
    fields.update(payload)
    item = knowledge.create_item(
        actor="investigation",
        canonical_key=key,
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr=statement,
        title_en=statement,
        statement=statement,
        limits="Pas d'OLS sur un équilibre.",
        type_payload=fields,
    )
    _prove(knowledge, item, document)
    return item


def _inputs(**overrides):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-18T10:00:00Z",
        "identification_design": "exogenous",
        "p0": "10",
        "p1": "12",
        "q0": "100",
        "q1": "80",
        "unit": "1",
    }
    payload.update(overrides)
    return payload


def test_plan_reads_each_candidate_fiche_before_filter():
    knowledge, document = _world()
    _fiche(
        knowledge,
        document,
        key=ARC,
        method_id="f13.elasticity.arc",
        statement="Élasticité d'arc si variation exogène.",
    )
    _fiche(
        knowledge,
        document,
        key=IV,
        method_id="f13.elasticity.iv",
        statement="Élasticité par instrument.",
    )
    route = plan("elasticite_prix", _inputs(), knowledge=knowledge)
    keys = {row["key"] for row in route.fiches_read}
    assert ARC in keys
    assert IV in keys
    assert route.spec.method_id == "f13.elasticity.arc"


def test_critique_when_not_discards_candidate_then_next_method():
    knowledge, document = _world()
    _fiche(
        knowledge,
        document,
        key=ARC,
        method_id="f13.elasticity.arc",
        statement="Arc interdit ici.",
        when_not_to_use=[{"text": "arc hors protocole de test", "gravity": "critique"}],
    )
    route = plan("elasticite_prix", _inputs(), knowledge=knowledge)
    assert route.discarded[0]["method_id"] == "f13.elasticity.arc"
    assert route.discarded[0]["check_id"] == "when_not_to_use"
    assert route.spec.method_id != "f13.elasticity.arc"
    envelope = Engine(knowledge.governance, knowledge=knowledge).dispatch(
        question_kind="elasticite_prix",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["method_id"] != "f13.elasticity.arc"
    assert envelope["error"]["code"] in {INSUFFICIENT_DATA, PRECONDITION_FAILED}


def test_dispatch_records_fiche_reads_and_automatic_check():
    knowledge, document = _world()
    _fiche(
        knowledge,
        document,
        key=ARC,
        method_id="f13.elasticity.arc",
        statement="Élasticité d'arc si variation exogène.",
    )
    envelope = Engine(knowledge.governance, knowledge=knowledge).dispatch(
        question_kind="elasticite_prix",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["method_id"] == "f13.elasticity.arc"
    assert "result" in envelope
    read = [item for item in envelope["trace"] if item.get("step") == "3"]
    assert read and any(row["key"] == ARC for row in read[0]["fiches"])
    check = [item for item in envelope["trace"] if item.get("step") == "11"]
    assert check[0]["accepted"] is True
    assert run_check(envelope=envelope)["accepted"] is True


def test_plan_without_knowledge_does_not_require_fiches():
    route = plan("elasticite_prix", _inputs())
    assert route.fiches_read == ()
    assert route.spec.method_id == "f13.elasticity.arc"
