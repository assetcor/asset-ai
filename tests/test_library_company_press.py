import json
from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import (
    COMPANY_PRESS_SOURCES,
    register_company_press_sources,
    register_first_sources,
)
from asset_ia.akb.library.ingest import RecordedClient, ingest_metadata
from asset_ia.akb.library.search import search
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.studies import create_study
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import Clock
from asset_ia.envelope import build_envelope
from asset_ia.errors import NON_CONVERGENCE, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.akb.library.ingest import ingest_native_pdf
from test_library_pdf import render_pdf

FIXTURES = Path("tests/fixtures/library")


def _library():
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    register_company_press_sources(gov)
    return ResearchLibrary(gov)


def _client():
    return RecordedClient(
        {
            ("edgar", "0000000001-26-000001"): json.loads(
                (FIXTURES / "edgar_submission.json").read_text(encoding="utf-8")
            ),
            ("marketaux", "00000000-0000-4000-8000-000000000001"): json.loads(
                (FIXTURES / "marketaux_news.json").read_text(encoding="utf-8")
            ),
            ("edgar", "rate"): {"status": "rate_limited"},
        }
    )


def test_edgar_filing_is_t4_with_license_and_no_full_text():
    lib = _library()
    stored = ingest_metadata(
        lib, _client(), source_id="edgar", identifier="0000000001-26-000001"
    )
    assert stored["tier"] == 4
    assert stored["license_class"] == "public_protege"
    assert stored["doc_type"] == "document_officiel"
    assert stored["text_stored"] is False
    assert stored["title"] == "Fixture Corp 10-K"
    source = lib.governance.get_source("edgar")
    assert source["tier"] == 4
    assert source["terms_checked_on"] == "2026-11-17"
    assert "req/s" not in source["rate_limit_note"]


def test_marketaux_article_is_t5_restreint_metadata_only():
    lib = _library()
    stored = ingest_metadata(
        lib,
        _client(),
        source_id="marketaux",
        identifier="00000000-0000-4000-8000-000000000001",
    )
    assert stored["tier"] == 5
    assert stored["license_class"] == "restreint"
    assert stored["doc_type"] == "presse"
    assert stored["text_stored"] is False
    assert stored["abstract"] is None
    assert "snippet" not in stored
    assert "This snippet" not in json.dumps(stored)


def test_niveaux_affiches_t4_and_t5_in_search():
    lib = _library()
    client = _client()
    ingest_metadata(lib, client, source_id="edgar", identifier="0000000001-26-000001")
    ingest_metadata(
        lib,
        client,
        source_id="marketaux",
        identifier="00000000-0000-4000-8000-000000000001",
    )
    payload = search(
        lib,
        {
            "text": "policy rates",
            "filters": {
                "verification_status": ["importe_non_verifie"],
                "max_tier": 5,
            },
            "mode": "fts",
            "k": 10,
        },
    )
    tiers = {item["document"]["tier"] for item in payload["results"]}
    labels = {item["document"]["tier_label"] for item in payload["results"]}
    assert 5 in tiers
    assert "T5" in labels
    assert any("T5" in note and "corroboration" in note for note in payload["warnings"])
    edgar = search(
        lib,
        {
            "text": "Fixture Corp",
            "filters": {
                "verification_status": ["importe_non_verifie"],
                "max_tier": 5,
            },
            "mode": "fts",
            "k": 10,
        },
    )
    assert edgar["results"][0]["document"]["tier"] == 4
    assert edgar["results"][0]["document"]["tier_label"] == "T4"
    assert any("T4" in note for note in edgar["warnings"])


def test_t5_without_corroboration_is_refused_as_proof():
    lib = _library()
    press = ingest_metadata(
        lib,
        _client(),
        source_id="marketaux",
        identifier="00000000-0000-4000-8000-000000000001",
    )
    try:
        create_study(
            lib,
            actor="investigation",
            question="effet des taux",
            objective="contexte",
            period_studied={"start": "2026-01-01", "end": "2026-01-31"},
            producer="investigation",
            sources_used=[{"document_id": press["document_id"]}],
            methods=[{"method_id": "f1.npv.npv", "method_version": "0.1"}],
            results={"note": "contexte presse"},
            limits="presse seule",
            uncertainties={"note": "fixture"},
            evidence={
                "plan_date": "2026-11-17",
                "sources_queried": [{"source_id": "marketaux", "query": "taux", "hits": 1}],
                "kept_documents": [
                    {
                        "document_id": press["document_id"],
                        "version_id": press["current_version_id"],
                    }
                ],
                "discarded_documents": [],
                "passages_used": [],
                "tables_used": [],
                "reproducibility": {"code_version": "test", "seeds": [], "dataset_versions": []},
                "counter_arguments": [{"query": "taux sans effet", "hits": 0}],
            },
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "LB-35" in error.cause
    else:
        raise AssertionError("presse T5 retenue comme preuve sans corroboration")


def test_t5_with_t2_corroboration_is_accepted(tmp_path):
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    register_company_press_sources(gov)
    lib = ResearchLibrary(gov, files_root=tmp_path)
    primary = ingest_native_pdf(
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
    structure_version(lib, primary["current_version_id"], actor="source_adapter")
    press = ingest_metadata(
        lib,
        _client(),
        source_id="marketaux",
        identifier="00000000-0000-4000-8000-000000000001",
    )
    passage_id = lib.documents[primary["document_id"]]["passages"][0]
    stored = create_study(
        lib,
        actor="investigation",
        question="effet des taux",
        objective="mesurer un effet",
        period_studied={"start": "2020-01-01", "end": "2020-12-31"},
        producer="investigation",
        sources_used=[
            {"document_id": primary["document_id"]},
            {"document_id": press["document_id"]},
        ],
        methods=[{"method_id": "f1.npv.npv", "method_version": "0.1"}],
        aqe_envelopes=[
            build_envelope(
                method_id="f1.npv.npv",
                method_version="0.1",
                inputs_used=[
                    {
                        "object_id": primary["document_id"],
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
        ],
        results={"value": "1.5", "unit": "%"},
        limits="presse en contexte",
        uncertainties={"note": "fixture"},
        evidence={
            "plan_date": "2026-11-17",
            "sources_queried": [{"source_id": "crossref", "query": "taux", "hits": 1}],
            "kept_documents": [
                {
                    "document_id": primary["document_id"],
                    "version_id": primary["current_version_id"],
                },
                {
                    "document_id": press["document_id"],
                    "version_id": press["current_version_id"],
                },
            ],
            "discarded_documents": [],
            "passages_used": [{"passage_id": passage_id}],
            "tables_used": [],
            "reproducibility": {"code_version": "test", "seeds": [], "dataset_versions": []},
            "counter_arguments": [{"query": "taux sans effet", "hits": 0}],
        },
    )
    assert stored["study_id"].startswith("int-")


def test_t_lb_16_rate_limit_does_not_lose_document():
    lib = _library()
    try:
        ingest_metadata(lib, _client(), source_id="edgar", identifier="rate")
    except AssetError as error:
        assert error.code == NON_CONVERGENCE
        assert "CK-LB-13" in error.cause
    else:
        raise AssertionError("limite de debit silencieuse")
    assert lib.documents == {}


def test_company_press_sources_are_two_and_dated():
    ids = {item["source_id"] for item in COMPANY_PRESS_SOURCES}
    assert ids == {"edgar", "marketaux"}
    for item in COMPANY_PRESS_SOURCES:
        assert item["terms_checked_on"].isoformat() == "2026-11-17"
        assert "pas de quota dans le code" in item["rate_limit_note"]
        assert "req/s" not in item["rate_limit_note"]


def test_restricted_full_text_still_refused():
    lib = _library()
    try:
        lib.create_document(
            actor="source_adapter",
            source_id="marketaux",
            title="Paywall",
            language="en",
            published_on=date(2026, 1, 15),
            version_published_on=date(2026, 1, 15),
            license_class="restreint",
            doc_type="presse",
            full_text="corps de l article",
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
        assert "CK-LB-07" in error.cause
    else:
        raise AssertionError("texte integral restreint stocke")


def test_company_press_sql_registers_sources():
    sql = Path("akb/migrations/0014_gov_company_press_sources.sql").read_text(encoding="utf-8")
    assert "'edgar'" in sql
    assert "'marketaux'" in sql
    assert "date '2026-11-17'" in sql
