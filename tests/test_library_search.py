from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.search import search
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from test_library_pdf import render_pdf


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _ingest(lib, text, **overrides):
    fields = dict(
        source_id="crossref",
        title="Fixture",
        language="fr",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )
    fields.update(overrides)
    stored = ingest_native_pdf(
        lib, pdf_bytes=render_pdf(text), actor="source_adapter", **fields
    )
    structure_version(lib, stored["current_version_id"], actor="source_adapter")
    return stored


def _filters(**extra):
    payload = {
        "verification_status": ["importe_non_verifie"],
        "exclude_retracted": True,
        "doc_types": ["article_revu", "working_paper", "rapport_institutionnel"],
        "published_from": "2015-01-01",
        "max_tier": 3,
    }
    payload.update(extra)
    return payload


def test_t_lb_10_taux_directeurs_with_filters_and_coverage(tmp_path):
    lib = _library(tmp_path)
    _ingest(
        lib,
        "1. Results\neffet des taux directeurs sur l investissement des entreprises\n",
    )
    payload = search(
        lib,
        {
            "text": "effet des taux directeurs",
            "languages": ["fr", "en"],
            "filters": _filters(),
            "mode": "hybrid",
            "k": 10,
        },
    )
    assert payload["coverage"]["candidates"] >= 1
    assert payload["coverage"]["vector_index"] == "non_branche"
    assert payload["coverage"]["last_harvest"] is None
    assert "crossref" in payload["coverage"]["sources_queried"]
    assert any("taux directeurs" in item["excerpt"] for item in payload["results"])
    assert payload["results"][0]["document"]["tier"] == 2
    assert "vector" not in payload["results"][0]["scores"]
    assert any("vectoriel" in note for note in payload["warnings"])


def test_t_lb_11_exact_figure_via_full_text(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest(lib, "1. Results\nSee table.\n")
    lib.add_table(
        stored["current_version_id"],
        actor="source_adapter",
        table={
            "caption": "Table 1",
            "columns": [{"name": "year", "unit": "a"}, {"name": "rate", "unit": "%"}],
            "rows": [["2020", "1.5"]],
            "units": {"year": "a", "rate": "%"},
        },
        position=1,
    )
    payload = search(
        lib,
        {
            "text": "1.5",
            "filters": _filters(),
            "mode": "fts",
            "k": 10,
        },
    )
    assert any(item.get("table_id") for item in payload["results"])
    assert payload["results"][0]["excerpt"] == "1.5"


def test_t_lb_15_model_change_marks_old_vectors(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest(lib, "1. Results\neffet des taux directeurs\n")
    lib.register_embedding_model(
        actor="orchestrator",
        embedding_model_id="embed.test.a",
        provider="test",
        model="toy-a",
        dimension=8,
    )
    lib.register_embedding_model(
        actor="orchestrator",
        embedding_model_id="embed.test.b",
        provider="test",
        model="toy-b",
        dimension=16,
    )
    lib.assign_embedding_model("embed.test.a", actor="orchestrator")
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    assert lib.passages[passage_id]["embedding_model"] == "embed.test.a"
    assert lib.passages[passage_id]["embedding_stale"] is False
    stale = lib.switch_embedding_model("embed.test.b", actor="surveillance")
    assert passage_id in stale
    assert lib.passages[passage_id]["embedding_stale"] is True
    assert lib.passages[passage_id]["embedding_model"] == "embed.test.a"
    assert any(
        event["action"] == "gov.index.reindex" for event in lib.governance.journal.events
    )


def test_search_without_status_filter_is_refused(tmp_path):
    lib = _library(tmp_path)
    _ingest(lib, "1. Results\neffet des taux directeurs\n")
    try:
        search(
            lib,
            {
                "text": "taux",
                "filters": {"max_tier": 3},
                "mode": "fts",
                "k": 5,
            },
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("requête sans statut acceptée")


def test_vector_mode_is_refused(tmp_path):
    lib = _library(tmp_path)
    _ingest(lib, "1. Results\neffet des taux directeurs\n")
    try:
        search(
            lib,
            {
                "text": "taux",
                "filters": _filters(),
                "mode": "vector",
                "k": 5,
            },
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "V-LB-02" in error.cause
    else:
        raise AssertionError("mode vectoriel accepté")


def test_retracted_document_excluded_by_default(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest(lib, "1. Results\neffet des taux directeurs\n")
    lib.documents[stored["document_id"]]["retraction_status"] = "retractation"
    payload = search(
        lib,
        {
            "text": "taux directeurs",
            "filters": _filters(),
            "mode": "fts",
            "k": 5,
        },
    )
    assert payload["results"] == []
    assert payload["coverage"]["candidates"] == 0
