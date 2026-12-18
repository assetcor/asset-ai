from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import WORD_WINDOW, structure_version
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from test_library_pdf import _libre_kwargs, render_pdf


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _ingest_text(lib: ResearchLibrary, text: str) -> dict:
    return ingest_native_pdf(
        lib,
        pdf_bytes=render_pdf(text),
        actor="source_adapter",
        **_libre_kwargs(),
    )


def test_citation_resolves_to_passage_with_section(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(
        lib,
        "1. Introduction\nAlpha sentence for citation.\n\n2. Results\nInvestment falls when rates rise.\n",
    )
    passages = structure_version(lib, stored["current_version_id"], actor="source_adapter")
    assert len(passages) == 2
    intro = passages[0]
    assert intro["section_path"] == "1. Introduction"
    assert intro["version_id"] == stored["current_version_id"]
    assert intro["passage_id"].endswith("-p0001")
    assert intro["language"] == "en"
    assert intro["is_excerpt"] is False
    assert intro.get("embedding_model") is None
    found = lib.resolve_citation(intro["passage_id"], "Alpha sentence for citation.")
    assert found["passage_id"] == intro["passage_id"]
    assert found["section_path"] == "1. Introduction"


def test_unknown_passage_is_ck_lb_09(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(lib, "1. Introduction\nAlpha sentence for citation.\n")
    structure_version(lib, stored["current_version_id"], actor="source_adapter")
    try:
        lib.resolve_citation("doc-2026-000000-v1-p0001", "Alpha sentence for citation.")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-LB-09" in error.cause
    else:
        raise AssertionError("citation vers un passage absent acceptée")


def test_quote_not_in_passage_is_ck_lb_10(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(lib, "1. Introduction\nAlpha sentence for citation.\n")
    passages = structure_version(lib, stored["current_version_id"], actor="source_adapter")
    try:
        lib.resolve_citation(passages[0]["passage_id"], "this quote is not in the passage")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-LB-10" in error.cause
    else:
        raise AssertionError("citation divergente du passage acceptée")


def test_table_is_separate_object_with_units(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(lib, "1. Results\nSee table.\n")
    structure_version(
        lib,
        stored["current_version_id"],
        actor="source_adapter",
        tables=[
            {
                "caption": "Table 1",
                "columns": [{"name": "year", "unit": "a"}, {"name": "rate", "unit": "%"}],
                "rows": [["2020", "1.5"]],
                "units": {"year": "a", "rate": "%"},
            }
        ],
    )
    tables = list(lib.tables.values())
    assert len(tables) == 1
    table = tables[0]
    assert table["verified"] is False
    assert table["units"]["rate"] == "%"
    assert "1.5" not in " ".join(item["text"] for item in lib.passages.values())
    assert table["table_id"].endswith("-t0001")


def test_table_without_units_is_refused(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(lib, "1. Results\nSee table.\n")
    try:
        structure_version(
            lib,
            stored["current_version_id"],
            actor="source_adapter",
            tables=[{"caption": "T", "columns": [{"name": "x"}], "rows": [["1"]]}],
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("tableau sans unité accepté")


def test_passage_requires_section_or_page(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(lib, "1. Introduction\nAlpha.\n")
    try:
        lib.add_passage(
            stored["current_version_id"],
            actor="source_adapter",
            text="Alpha.",
            position=1,
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "CK-LB-08" in error.cause
    else:
        raise AssertionError("passage sans emplacement accepté")


def test_long_section_splits_on_word_window(tmp_path):
    lib = _library(tmp_path)
    words = [f"w{i:04d}" for i in range(WORD_WINDOW + 20)]
    stored = _ingest_text(lib, "1. Body\n" + " ".join(words) + "\n")
    passages = structure_version(lib, stored["current_version_id"], actor="source_adapter")
    assert len(passages) == 2
    assert passages[0]["text"].split()[0] == "w0000"
    assert passages[1]["text"].split()[0] == f"w{WORD_WINDOW:04d}"
    assert WORD_WINDOW == 500


def test_references_are_not_passages(tmp_path):
    lib = _library(tmp_path)
    stored = _ingest_text(
        lib,
        "1. Results\nA finding.\n\n2. References\nCarberry J. 2008. Silly string.\n",
    )
    passages = structure_version(lib, stored["current_version_id"], actor="source_adapter")
    version = lib.versions[stored["current_version_id"]]
    assert [item["section_path"] for item in passages] == ["1. Results"]
    assert version["references"] == ["Carberry J. 2008. Silly string."]


def test_cannot_structure_without_stored_text(tmp_path):
    lib = _library(tmp_path)
    stored = lib.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Metadata only",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    try:
        structure_version(lib, stored["current_version_id"], actor="source_adapter")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("structuration sans texte acceptée")


def test_structure_sql_has_rls_and_no_vector():
    sql = Path("akb/migrations/0008_ar_structure.sql").read_text(encoding="utf-8")
    for table in ("ar.passages", "ar.extracted_tables"):
        assert f"create table {table} " in sql
        assert f"alter table {table} enable row level security;" in sql
        assert f"alter table {table} force row level security;" in sql
    assert "vector(" not in sql
    assert "embedding" not in sql
