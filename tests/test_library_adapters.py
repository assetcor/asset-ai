import json
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import RecordedClient, ingest_metadata
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance

FIXTURES = Path("tests/fixtures/library")


def _library():
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov)


def _payloads():
    crossref = json.loads((FIXTURES / "crossref_work.json").read_text(encoding="utf-8"))
    openalex = json.loads((FIXTURES / "openalex_work.json").read_text(encoding="utf-8"))
    arxiv_tb01 = (FIXTURES / "arxiv_tb01.xml").read_text(encoding="utf-8")
    arxiv_tb03 = (FIXTURES / "arxiv_tb03.xml").read_text(encoding="utf-8")
    return {
        ("crossref", "10.5555/12345678"): crossref,
        ("openalex", "10.5555/12345678"): openalex,
        ("arxiv", "hep-ex/0307015"): arxiv_tb01,
        ("arxiv", "0706.12345"): arxiv_tb03,
    }


def test_t_lb_01_arxiv_metadata_cc0_three_dates_license_read():
    lib = _library()
    stored = ingest_metadata(
        lib,
        RecordedClient(_payloads()),
        source_id="arxiv",
        identifier="hep-ex/0307015",
    )
    assert stored["source_id"] == "arxiv"
    assert stored["license_class"] == "public_protege"
    assert "CC0" in stored["access_conditions"]
    assert stored["published_on"] == "2007-02-27"
    assert lib.versions[stored["current_version_id"]]["published_on"] == "2007-06-25"
    assert stored["collected_on"].startswith("2026-11-17T")
    assert stored["external_ids"]["arxiv"] == "hep-ex/0307015"
    assert stored["text_stored"] is False
    assert stored.get("passages") in (None, [])
    assert stored["doc_type"] == "preprint"


def test_t_lb_02_crossref_and_openalex_reconcile_to_one_document():
    lib = _library()
    client = RecordedClient(_payloads())
    first = ingest_metadata(lib, client, source_id="crossref", identifier="10.5555/12345678")
    second = ingest_metadata(lib, client, source_id="openalex", identifier="10.5555/12345678")
    assert first["document_id"] == second["document_id"]
    assert len(lib.documents) == 1
    ids = second["external_ids"]
    assert ids["doi"] == "10.5555/12345678"
    assert ids["openalex"] == "W0000000001"
    assert second["license_class"] == "libre"
    assert second["published_on"] == "2008-08-13"


def test_t_lb_03_arxiv_nber_journal_one_canonical_document():
    lib = _library()
    client = RecordedClient(_payloads())
    preprint = ingest_metadata(lib, client, source_id="arxiv", identifier="0706.12345")
    journal = ingest_metadata(lib, client, source_id="crossref", identifier="10.5555/12345678")
    catalog = ingest_metadata(lib, client, source_id="openalex", identifier="10.5555/12345678")
    assert preprint["document_id"] == journal["document_id"] == catalog["document_id"]
    assert len(lib.documents) == 1
    ids = catalog["external_ids"]
    assert ids["doi"] == "10.5555/12345678"
    assert ids["arxiv"] == "0706.12345"
    assert ids["nber"] == "w99999"
    assert ids["openalex"] == "W0000000001"


def test_unresolved_identifier_is_ck_lb_04():
    lib = _library()
    try:
        ingest_metadata(
            lib,
            RecordedClient(_payloads()),
            source_id="crossref",
            identifier="10.0000/absent",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-LB-04" in error.cause
    else:
        raise AssertionError("identifiant non résolu accepté")


def test_duplicate_doi_is_not_a_second_document():
    lib = _library()
    client = RecordedClient(_payloads())
    ingest_metadata(lib, client, source_id="crossref", identifier="10.5555/12345678")
    ingest_metadata(lib, client, source_id="crossref", identifier="10.5555/12345678")
    assert len(lib.documents) == 1


def test_adapters_have_no_http_and_no_hardcoded_quotas():
    root = Path("src/asset_ia/akb/library")
    forbidden = ("urllib", "requests", "http.client", "req/s", "requests per")
    for path in root.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        for needle in forbidden:
            assert needle not in text, f"{needle} dans {path}"
