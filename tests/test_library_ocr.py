import hashlib
from datetime import date, datetime, timezone
from decimal import Decimal
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.extract import extract_native_pdf, has_native_text
from asset_ia.akb.library.ingest import RecordedOcr, ingest_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from test_library_pdf import render_pdf


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _libre_kwargs():
    return dict(
        source_id="crossref",
        title="Scanned PDF fixture",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )


def _recorded(pdf_bytes: bytes, text: str, confidence: str = "0.5") -> RecordedOcr:
    digest = hashlib.sha256(pdf_bytes).hexdigest()
    return RecordedOcr({digest: {"text": text, "extraction_confidence": confidence}})


def test_t_lb_05_scanned_pdf_triggers_ocr(tmp_path):
    lib = _library(tmp_path)
    pdf = render_pdf(native=False)
    assert has_native_text(pdf) is False
    client = _recorded(pdf, "1. Results\nGDP grew 42 percent\n")
    stored = ingest_pdf(
        lib,
        pdf_bytes=pdf,
        actor="source_adapter",
        ocr_client=client,
        **_libre_kwargs(),
    )
    version = lib.versions[stored["current_version_id"]]
    assert version["extraction_method"] == "ocr"
    assert version["extraction_confidence"] == Decimal("0.5")
    assert version["numeric_verified"] is False
    assert "42" in version["unverified_numerics"]
    assert "GDP grew 42 percent" in version["text"]
    assert version["text_stored"] is True


def test_t_lb_06_native_pdf_does_not_use_ocr_client(tmp_path):
    lib = _library(tmp_path)
    pdf = render_pdf("Native text sample")
    assert has_native_text(pdf) is True
    stored = ingest_pdf(
        lib,
        pdf_bytes=pdf,
        actor="source_adapter",
        ocr_client=RecordedOcr({}),
        **_libre_kwargs(),
    )
    version = lib.versions[stored["current_version_id"]]
    assert version["extraction_method"] == "texte_natif"
    assert version["extraction_method"] != "ocr"
    assert version["numeric_verified"] is not False


def test_scan_without_ocr_client_is_refused(tmp_path):
    lib = _library(tmp_path)
    try:
        ingest_pdf(
            lib,
            pdf_bytes=render_pdf(native=False),
            actor="source_adapter",
            **_libre_kwargs(),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "OCR" in error.cause or "ocr" in error.cause
    else:
        raise AssertionError("scan sans client OCR accepté")


def test_ocr_without_confidence_is_ck_lb_05():
    pdf = render_pdf(native=False)
    digest = hashlib.sha256(pdf).hexdigest()
    client = RecordedOcr({digest: {"text": "no confidence"}})
    try:
        client.extract(pdf)
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "CK-LB-05" in error.cause
    else:
        raise AssertionError("OCR sans confiance accepté")


def test_restricted_scan_is_not_sent_to_ocr(tmp_path):
    lib = _library(tmp_path)
    pdf = render_pdf(native=False)
    try:
        ingest_pdf(
            lib,
            pdf_bytes=pdf,
            actor="source_adapter",
            ocr_client=_recorded(pdf, "secret 99"),
            source_id="crossref",
            title="Paywall scan",
            language="en",
            published_on=date(2026, 1, 15),
            version_published_on=date(2026, 1, 15),
            license_class="restreint",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("scan restreint envoyé à l'OCR")
    assert lib.documents == {}


def test_native_extractor_still_refuses_scans():
    try:
        extract_native_pdf(render_pdf(native=False))
    except AssetError as error:
        assert error.code == "INSUFFICIENT_DATA"
    else:
        raise AssertionError("extracteur natif a lu un scan")


def test_ocr_sql_adds_numeric_verified():
    sql = Path("akb/migrations/0012_ar_ocr.sql").read_text(encoding="utf-8")
    assert "numeric_verified" in sql
    assert "unverified_numerics" in sql
    assert "alter table ar.document_versions" in sql
