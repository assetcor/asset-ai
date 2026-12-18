from datetime import date, datetime, timezone
from decimal import Decimal
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.extract import EXTRACTION_METHODS, MAX_PDF_BYTES, extract_native_pdf
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, OUT_OF_DOMAIN, AssetError
from asset_ia.governance import Governance


def render_pdf(text: str = "", *, native: bool = True) -> bytes:
    if native:
        escaped = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        stream = f"BT /F1 12 Tf 72 720 Td ({escaped}) Tj ET\n"
    else:
        stream = "% image-only page, no text operators\n"
    stream_b = stream.encode("latin-1")
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
        "/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
        f"<< /Length {len(stream_b)} >>\nstream\n".encode("latin-1")
        + stream_b
        + b"endstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    chunks = [b"%PDF-1.4\n"]
    offsets = [0]
    for index, body in enumerate(objects, start=1):
        offsets.append(sum(len(part) for part in chunks))
        if isinstance(body, bytes):
            chunks.append(f"{index} 0 obj\n".encode("latin-1") + body + b"\nendobj\n")
        else:
            chunks.append(f"{index} 0 obj\n{body}\nendobj\n".encode("latin-1"))
    xref_at = sum(len(part) for part in chunks)
    xref = ["xref", f"0 {len(objects) + 1}", "0000000000 65535 f "]
    for offset in offsets[1:]:
        xref.append(f"{offset:010d} 00000 n ")
    trailer = (
        "\n".join(xref)
        + f"\ntrailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
        + f"startxref\n{xref_at}\n%%EOF\n"
    )
    chunks.append(trailer.encode("latin-1"))
    return b"".join(chunks)


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _libre_kwargs():
    return dict(
        source_id="crossref",
        title="Native PDF fixture",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )


def test_t_lb_06_native_pdf_does_not_use_ocr(tmp_path):
    lib = _library(tmp_path)
    stored = ingest_native_pdf(
        lib,
        pdf_bytes=render_pdf("Native text sample"),
        actor="source_adapter",
        **_libre_kwargs(),
    )
    version = lib.versions[stored["current_version_id"]]
    assert version["extraction_method"] == "texte_natif"
    assert version["extraction_confidence"] == Decimal("1")
    assert version["text_stored"] is True
    assert version["storage_path"]
    assert version["content_hash"]
    assert "Native text sample" in version["text"]
    assert Path(version["storage_path"]).is_file()
    assert version["extraction_method"] != "ocr"


def test_t_lb_09_restricted_pdf_stores_no_full_text(tmp_path):
    lib = _library(tmp_path)
    payload = render_pdf("secret full text")
    try:
        ingest_native_pdf(
            lib,
            pdf_bytes=payload,
            actor="source_adapter",
            source_id="crossref",
            title="Paywall PDF",
            language="en",
            published_on=date(2026, 1, 15),
            version_published_on=date(2026, 1, 15),
            license_class="restreint",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("PDF restreint accepté")
    assert lib.documents == {}
    assert lib.versions == {}
    assert list(tmp_path.iterdir()) == []


def test_public_protege_pdf_does_not_store_text(tmp_path):
    lib = _library(tmp_path)
    try:
        ingest_native_pdf(
            lib,
            pdf_bytes=render_pdf("preprint body"),
            actor="source_adapter",
            source_id="arxiv",
            title="Preprint PDF",
            language="en",
            published_on=date(2026, 3, 1),
            version_published_on=date(2026, 3, 1),
            license_class="public_protege",
            doc_type="preprint",
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
        assert "CK-LB-07" in error.cause
    else:
        raise AssertionError("texte public_protege stocké")
    assert list(tmp_path.iterdir()) == []


def test_scanned_pdf_does_not_trigger_ocr():
    try:
        extract_native_pdf(render_pdf(native=False))
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
        assert "ocr" in error.cause.lower() or "OCR" in error.cause
        assert "texte_natif" in error.cause or "natif" in error.cause
    else:
        raise AssertionError("PDF scanné envoyé à l'OCR")


def test_duplicate_fingerprint_is_ck_lb_03(tmp_path):
    lib = _library(tmp_path)
    pdf = render_pdf("same bytes")
    ingest_native_pdf(lib, pdf_bytes=pdf, actor="source_adapter", **_libre_kwargs())
    second = dict(_libre_kwargs())
    second["title"] = "Copy"
    try:
        ingest_native_pdf(lib, pdf_bytes=pdf, actor="source_adapter", **second)
    except AssetError as error:
        assert error.code == "PRECONDITION_FAILED"
        assert "CK-LB-03" in error.cause
    else:
        raise AssertionError("empreinte dupliquée acceptée")


def test_malformed_pdf_is_refused():
    try:
        extract_native_pdf(b"this is not a pdf")
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("PDF malformé accepté")


def test_oversized_pdf_is_refused(monkeypatch):
    import asset_ia.akb.library.extract as extract

    monkeypatch.setattr(extract, "MAX_PDF_BYTES", 32)
    try:
        extract_native_pdf(render_pdf("tiny") + b"\x00" * 40)
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("PDF trop volumineux accepté")
    assert MAX_PDF_BYTES == 50 * 1024 * 1024


def test_a_non_text_stream_with_an_open_parenthesis_is_skipped():
    binary = b"5 0 obj\n<< /Length 3 >>\nstream\n(\xff\nendstream\nendobj\n"
    result = extract_native_pdf(render_pdf("Manual") + binary)
    assert "Manual" in result["text"]


def test_extraction_always_carries_method_and_confidence():
    result = extract_native_pdf(render_pdf("CK-LB-05"))
    assert result["extraction_method"] == "texte_natif"
    assert result["extraction_confidence"] == Decimal("1")
    assert result["extraction_method"] in EXTRACTION_METHODS
