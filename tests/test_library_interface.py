from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.interface import dispatch
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from test_library_pdf import render_pdf


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _message(library: ResearchLibrary, message_type: str, sender: str, payload: dict) -> dict:
    now = library.governance.clock.now()
    return build_message(
        message_type=message_type,
        message_id=new_object_id("msg-", now=now),
        task_id="task-202611170001",
        sent_at=iso_utc(now),
        sender=sender,
        payload=payload,
    )


def _seed(lib: ResearchLibrary) -> dict:
    stored = ingest_native_pdf(
        lib,
        pdf_bytes=render_pdf(
            "1. Results\neffet des taux directeurs sur l investissement des entreprises\n"
        ),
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


def test_search_request_returns_typed_result(tmp_path):
    lib = _library(tmp_path)
    _seed(lib)
    reply = dispatch(
        lib,
        _message(
            lib,
            "library.search.request",
            "investigation",
            {
                "request_id": "search-taux",
                "query": {
                    "text": "effet des taux directeurs",
                    "languages": ["fr"],
                    "filters": {"verification_status": ["importe_non_verifie"]},
                    "mode": "fts",
                    "k": 5,
                },
            },
        ),
    )
    assert reply["message_type"] == "library.search.result"
    assert reply["payload"]["request_id"] == "search-taux"
    assert reply["payload"]["results"]
    assert "vector_index" in reply["payload"]["coverage"]


def test_t_lb_12_invented_citation_is_blocked(tmp_path):
    lib = _library(tmp_path)
    _seed(lib)
    reply = dispatch(
        lib,
        _message(
            lib,
            "library.validation.request",
            "response",
            {
                "controls": ["CK-LB-09", "CK-LB-10"],
                "citation": {
                    "passage_id": "doc-2026-000000-v1-p0001",
                    "quote": "Les taux n ont aucun effet.",
                },
            },
        ),
    )
    assert reply["message_type"] == "library.validation.result"
    assert reply["payload"]["accepted"] is False
    assert reply["payload"]["error"]["code"] == PRECONDITION_FAILED
    assert "CK-LB-09" in reply["payload"]["error"]["cause"]


def test_real_citation_is_accepted(tmp_path):
    lib = _library(tmp_path)
    stored = _seed(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    quote = lib.passages[passage_id]["text"]
    reply = dispatch(
        lib,
        _message(
            lib,
            "library.validation.request",
            "validation",
            {
                "controls": ["CK-LB-09", "CK-LB-10"],
                "citation": {"passage_id": passage_id, "quote": quote},
            },
        ),
    )
    assert reply["message_type"] == "library.validation.result"
    assert reply["payload"]["accepted"] is True
    assert reply["payload"]["passage_id"] == passage_id


def test_document_register_refuses_missing_license(tmp_path):
    lib = _library(tmp_path)
    try:
        dispatch(
            lib,
            _message(
                lib,
                "library.document.register",
                "source_adapter",
                {
                    "source_id": "crossref",
                    "title": "Sans licence",
                    "language": "en",
                    "published_on": "2026-01-15",
                    "version_published_on": "2026-01-15",
                    "doc_type": "article_revu",
                    "extraction_method": "api_metadata",
                },
            ),
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("enregistrement sans licence accepté")


def test_document_register_from_adapter(tmp_path):
    lib = _library(tmp_path)
    reply = dispatch(
        lib,
        _message(
            lib,
            "library.document.register",
            "source_adapter",
            {
                "source_id": "crossref",
                "title": "Registered article",
                "language": "en",
                "published_on": "2026-01-15",
                "version_published_on": "2026-01-15",
                "license_class": "libre",
                "doc_type": "article_revu",
                "extraction_method": "api_metadata",
                "authors": ["Fixture Author"],
            },
        ),
    )
    assert reply["message_type"] == "library.validation.result"
    assert reply["payload"]["accepted"] is True
    assert reply["payload"]["object_id"].startswith("doc-2026-")


def test_response_cannot_register_a_document(tmp_path):
    lib = _library(tmp_path)
    try:
        dispatch(
            lib,
            _message(
                lib,
                "library.document.register",
                "response",
                {
                    "source_id": "crossref",
                    "title": "Usurpation",
                    "language": "en",
                    "published_on": "2026-01-15",
                    "version_published_on": "2026-01-15",
                    "license_class": "libre",
                    "doc_type": "article_revu",
                    "extraction_method": "api_metadata",
                },
            ),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("response a enregistré un document")
