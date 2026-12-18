from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.interface import dispatch
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.studies import STUDY_STATUSES, create_study, set_study_status
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import Clock, iso_utc
from asset_ia.envelope import build_envelope
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from test_library_pdf import render_pdf


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _seed_doc(lib: ResearchLibrary) -> dict:
    stored = ingest_native_pdf(
        lib,
        pdf_bytes=render_pdf("1. Results\neffet des taux directeurs\n"),
        actor="source_adapter",
        source_id="crossref",
        title="Fixture",
        language="fr",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )
    structure_version(lib, stored["current_version_id"], actor="source_adapter")
    return stored


def _envelope(document_id: str) -> dict:
    return build_envelope(
        method_id="f1.npv.npv",
        method_version="0.1",
        inputs_used=[
            {
                "object_id": document_id,
                "version": "v1",
                "as_of": "2026-11-17T00:00:00Z",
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
        result={"value": "1.5", "unit": "%"},
    )


def _evidence(stored: dict, passage_id: str) -> dict:
    return {
        "plan_date": "2026-11-17",
        "sources_queried": [{"source_id": "crossref", "query": "taux", "hits": 1}],
        "kept_documents": [
            {"document_id": stored["document_id"], "version_id": stored["current_version_id"]}
        ],
        "discarded_documents": [],
        "passages_used": [{"passage_id": passage_id}],
        "tables_used": [],
        "reproducibility": {
            "code_version": "test",
            "seeds": [],
            "dataset_versions": [],
        },
            "counter_arguments": [{"query": "taux directeurs effet nul", "hits": 0}],
    }


def _payload(stored: dict, passage_id: str, *, envelopes, results):
    return {
        "question": "effet des taux directeurs",
        "objective": "mesurer un effet",
        "period_studied": {"start": "2020-01-01", "end": "2020-12-31"},
        "producer": "investigation",
        "sources_used": [
            {"document_id": stored["document_id"], "version_id": stored["current_version_id"]}
        ],
        "methods": [{"method_id": "f1.npv.npv", "method_version": "0.1"}],
        "aqe_envelopes": envelopes,
        "results": results,
        "limits": "echantillon de test",
        "uncertainties": {"note": "fixture"},
        "evidence": _evidence(stored, passage_id),
    }


def _message(lib, payload, sender="investigation"):
    now = lib.governance.clock.now()
    return build_message(
        message_type="library.study.register",
        message_id=new_object_id("msg-", now=now),
        task_id="task-202611170001",
        sent_at=iso_utc(now),
        sender=sender,
        payload=payload,
    )


def test_t_lb_14_numeric_study_without_envelope_is_refused(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    try:
        dispatch(
            lib,
            _message(
                lib,
                _payload(
                    stored,
                    passage_id,
                    envelopes=[],
                    results={"value": "1.5", "unit": "%"},
                ),
            ),
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "CK-LB-11" in error.cause
    else:
        raise AssertionError("étude chiffrée sans enveloppe acceptée")


def test_numeric_study_with_envelope_is_accepted(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    reply = dispatch(
        lib,
        _message(
            lib,
            _payload(
                stored,
                passage_id,
                envelopes=[_envelope(stored["document_id"])],
                results={"value": "1.5", "unit": "%"},
            ),
        ),
    )
    assert reply["payload"]["accepted"] is True
    study_id = reply["payload"]["object_id"]
    assert study_id.startswith("int-2026-")
    assert lib.studies[study_id]["validation_status"] == "en_cours"
    assert study_id in lib.governance.objects


def test_investigation_cannot_mark_study_validated(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    study = create_study(
        lib,
        actor="investigation",
        **{
            k: v
            for k, v in _payload(
                stored,
                passage_id,
                envelopes=[_envelope(stored["document_id"])],
                results={"value": "1.5", "unit": "%"},
            ).items()
        },
    )
    set_study_status(lib, study["study_id"], actor="investigation", status="terminee")
    set_study_status(
        lib, study["study_id"], actor="investigation", status="en_attente_validation"
    )
    try:
        set_study_status(lib, study["study_id"], actor="investigation", status="validee")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("agent a validé sa propre étude")
    set_study_status(lib, study["study_id"], actor="validation", status="validee")
    assert lib.studies[study["study_id"]]["validation_status"] == "validee"


def test_study_sql_enables_rls():
    sql = Path("akb/migrations/0009_ar_studies.sql").read_text(encoding="utf-8")
    assert "create table ar.internal_studies " in sql
    assert "alter table ar.internal_studies enable row level security;" in sql
    assert "alter table ar.internal_studies force row level security;" in sql
    for status in STUDY_STATUSES:
        assert f"'{status}'" in sql


def test_missing_evidence_is_refused(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    payload = _payload(
        stored,
        passage_id,
        envelopes=[_envelope(stored["document_id"])],
        results={"value": "1.5", "unit": "%"},
    )
    payload.pop("evidence")
    try:
        dispatch(lib, _message(lib, payload))
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("étude sans dossier de preuves acceptée")
