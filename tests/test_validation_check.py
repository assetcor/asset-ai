from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock, iso_utc
from asset_ia.envelope import build_envelope
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.validation.check import run_check


def _envelope(**overrides):
    payload = dict(
        method_id="aqe.placeholder.identity",
        method_version="0.1",
        inputs_used=[
            {
                "object_id": "doc-2026-000123",
                "version": "1",
                "as_of": "2026-11-16T00:00:00Z",
            }
        ],
        assumptions=[],
        checks=[],
        warnings=[],
        limitations=[],
        alternatives=[],
        robustness={},
        confidence_status={"status": "non_calculable", "components": {}},
        run_id="run-20261117-000001",
        task_id="task-202611170001",
        data_class="interne",
        result={"value": "1.25", "unit": "1"},
    )
    payload.update(overrides)
    return build_envelope(**payload)


def test_envelope_check_accepts_a_complete_result():
    report = run_check(envelope=_envelope())
    assert report["accepted"] is True
    assert "ENVELOPE" in report["controls"]


def test_envelope_check_rejects_knowledge_ref_without_ck_key():
    report = run_check(
        envelope={
            "schema_version": "1",
            "method_id": "aqe.placeholder.identity",
            "method_version": "0.1",
            "inputs_used": [
                {
                    "object_id": "doc-2026-000123",
                    "version": "1",
                    "as_of": "2026-11-16T00:00:00Z",
                }
            ],
            "assumptions": [],
            "checks": [],
            "warnings": [],
            "limitations": [],
            "alternatives": [],
            "robustness": {},
            "confidence_status": {"status": "non_calculable", "components": {}},
            "run_id": "run-20261117-000001",
            "task_id": "task-202611170001",
            "data_class": "interne",
            "result": {"value": "1.25", "unit": "1"},
            "knowledge_ref": {"key": "bad", "version": "v1.0", "status_at_run": "none"},
        }
    )
    assert report["accepted"] is False
    assert report["error"]["code"] == "INPUT_INVALID"


def test_item_without_evidence_fails_kc_05():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    knowledge = CoreKnowledge(gov)
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Définition de test.",
    )
    report = run_check(item_id=item["canonical_key"], knowledge=knowledge)
    assert report["accepted"] is False
    assert "KC-05" in report["error"]["cause"]


def test_item_with_evidence_passes():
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
    report = run_check(item_id=item["canonical_key"], knowledge=knowledge)
    assert report["accepted"] is True
    assert "KC-05" in report["controls"]


def test_validation_check_message_is_wired():
    system = AssetIA(Clock(datetime(2026, 11, 16, 12, 0, tzinfo=timezone.utc)))
    incoming = build_message(
        message_type="validation.check.request",
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id="task-0041",
        sent_at=iso_utc(system.clock.now()),
        sender="validation",
        payload={"envelope": _envelope()},
    )
    reply = system.handle(incoming)
    assert reply["message_type"] == "validation.check.result"
    assert reply["payload"]["accepted"] is True
