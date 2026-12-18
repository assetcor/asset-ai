from datetime import date, datetime, timezone

from asset_ia.akb.library.catalog import FIRST_SOURCES, register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance


def _library():
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov)


def test_first_sources_are_registered_with_verification_date():
    lib = _library()
    for source_id in ("crossref", "openalex", "arxiv"):
        record = lib.governance.get_source(source_id)
        assert record["terms_checked_on"] == "2026-10-30"
        assert record["rate_limit_note"]
        assert "req/s" not in record["rate_limit_note"]
    assert lib.governance.get_source("crossref")["license_class"] == "libre"
    assert lib.governance.get_source("openalex")["license_class"] == "libre"
    assert lib.governance.get_source("arxiv")["license_class"] == "public_protege"
    assert lib.governance.get_source("openalex")["key_ref"] == "OPENALEX_API_KEY"
    assert {item["source_id"] for item in FIRST_SOURCES} == {"crossref", "openalex", "arxiv"}


def test_create_document_from_crossref_metadata():
    lib = _library()
    stored = lib.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Example article",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    assert stored["document_id"].startswith("doc-2026-")
    assert stored["source_id"] == "crossref"
    assert stored["text_stored"] is False
    assert stored["collected_on"].startswith("2026-11-17T")
    assert stored["document_id"] in lib.governance.objects


def test_missing_license_is_refused():
    lib = _library()
    try:
        lib.create_document(
            actor="source_adapter",
            source_id="crossref",
            title="Sans licence",
            language="en",
            published_on=date(2026, 1, 15),
            version_published_on=date(2026, 1, 15),
            license_class="",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "CK-LB-01" in error.cause
    else:
        raise AssertionError("document sans licence accepté")


def test_restricted_metadata_has_no_full_text():
    lib = _library()
    stored = lib.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Paywall",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="restreint",
        doc_type="article_revu",
    )
    assert stored["text_stored"] is False
    assert stored["license_class"] == "restreint"


def test_full_text_refused_for_public_protege():
    lib = _library()
    try:
        lib.create_document(
            actor="source_adapter",
            source_id="arxiv",
            title="Preprint",
            language="en",
            published_on=date(2026, 3, 1),
            version_published_on=date(2026, 3, 1),
            license_class="public_protege",
            doc_type="preprint",
            full_text="corps du papier",
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
        assert "CK-LB-07" in error.cause
    else:
        raise AssertionError("texte intégral public_protege stocké")


def test_incoherent_dates_are_refused():
    lib = _library()
    try:
        lib.create_document(
            actor="source_adapter",
            source_id="crossref",
            title="Dates",
            language="en",
            published_on=date(2026, 12, 1),
            version_published_on=date(2026, 12, 1),
            license_class="libre",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-LB-02" in error.cause
    else:
        raise AssertionError("publication postérieure à la collecte acceptée")


def test_response_engine_cannot_create_a_document():
    lib = _library()
    try:
        lib.create_document(
            actor="response",
            source_id="crossref",
            title="Usurpation",
            language="fr",
            published_on=date(2026, 1, 15),
            version_published_on=date(2026, 1, 15),
            license_class="libre",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("response a écrit un document")


def test_library_sql_enables_rls():
    from pathlib import Path

    sql = Path("akb/migrations/0007_ar_library.sql").read_text(encoding="utf-8")
    for table in ("ar.documents", "ar.document_versions"):
        assert f"create table {table} " in sql
        assert f"alter table {table} enable row level security;" in sql
        assert f"alter table {table} force row level security;" in sql
    assert "gov_sources" in sql
    assert "crossref" in sql
    assert "openalex" in sql
    assert "arxiv" in sql
    assert "vector(" not in sql
