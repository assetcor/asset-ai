from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import (
    INSTITUTIONAL_SOURCES,
    register_first_sources,
    register_institutional_sources,
)
from asset_ia.akb.library.ingest import RecordedClient, ingest_metadata
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance

FIXTURES = Path("tests/fixtures/library")


def _library():
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    register_institutional_sources(gov)
    return ResearchLibrary(gov)


def _client():
    return RecordedClient(
        {
            ("ecb", "ecb.wp9999"): (FIXTURES / "ecb_wp.rss").read_text(encoding="utf-8"),
            ("imf", "fixture-9999"): (FIXTURES / "imf_weo.rss").read_text(encoding="utf-8"),
            ("bis", "work9999"): (FIXTURES / "bis_wp.rss").read_text(encoding="utf-8"),
            ("oecd", "fixture-9999"): (FIXTURES / "oecd_pub.rss").read_text(encoding="utf-8"),
            ("eurostat", "fixture-9999"): (FIXTURES / "eurostat_pub.rss").read_text(
                encoding="utf-8"
            ),
            ("insee", "fixture-9999"): (FIXTURES / "insee_pub.rss").read_text(encoding="utf-8"),
            ("worldbank", "00000001"): (FIXTURES / "worldbank_wds.json").read_text(
                encoding="utf-8"
            ),
        }
    )


def test_t_lb_04_ecb_document_is_t1_with_license():
    lib = _library()
    stored = ingest_metadata(lib, _client(), source_id="ecb", identifier="ecb.wp9999")
    assert stored["license_class"] == "public_protege"
    assert stored["tier"] == 1
    assert stored["doc_type"] == "working_paper"
    assert stored["text_stored"] is False
    assert stored["source_id"] == "ecb"
    source = lib.governance.get_source("ecb")
    assert source["tier"] == 1
    assert source["terms_checked_on"] == "2026-11-17"
    assert source["terms_url"]


def test_institutional_licenses_from_official_terms():
    lib = _library()
    client = _client()
    ecb = ingest_metadata(lib, client, source_id="ecb", identifier="ecb.wp9999")
    imf = ingest_metadata(lib, client, source_id="imf", identifier="fixture-9999")
    bis = ingest_metadata(lib, client, source_id="bis", identifier="work9999")
    oecd = ingest_metadata(lib, client, source_id="oecd", identifier="fixture-9999")
    eurostat = ingest_metadata(lib, client, source_id="eurostat", identifier="fixture-9999")
    insee = ingest_metadata(lib, client, source_id="insee", identifier="fixture-9999")
    worldbank = ingest_metadata(lib, client, source_id="worldbank", identifier="00000001")
    assert ecb["license_class"] == "public_protege"
    assert imf["license_class"] == "public_protege"
    assert bis["license_class"] == "public_protege"
    assert oecd["license_class"] == "libre"
    assert eurostat["license_class"] == "libre"
    assert insee["license_class"] == "libre"
    assert worldbank["license_class"] == "public_protege"
    assert worldbank["doc_type"] == "rapport_institutionnel"
    assert all(item["tier"] == 1 for item in (ecb, imf, bis, oecd, eurostat, insee, worldbank))
    assert all(item["text_stored"] is False for item in (ecb, imf, bis, oecd, eurostat, insee, worldbank))


def test_institutional_sources_are_seven_and_dated():
    ids = {item["source_id"] for item in INSTITUTIONAL_SOURCES}
    assert ids == {"ecb", "imf", "bis", "oecd", "worldbank", "eurostat", "insee"}
    for item in INSTITUTIONAL_SOURCES:
        assert item["tier"] == 1
        assert item["terms_checked_on"].isoformat() == "2026-11-17"
        assert "pas de quota dans le code" in item["rate_limit_note"]
        assert "req/s" not in item["rate_limit_note"]


def test_unknown_ecb_identifier_is_ck_lb_04():
    lib = _library()
    try:
        ingest_metadata(lib, _client(), source_id="ecb", identifier="ecb.wp0000")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-LB-04" in error.cause
    else:
        raise AssertionError("identifiant BCE non résolu accepté")


def test_institutional_sql_registers_sources():
    sql = Path("akb/migrations/0013_gov_institutional_sources.sql").read_text(encoding="utf-8")
    for source_id in ("ecb", "imf", "bis", "oecd", "worldbank", "eurostat", "insee"):
        assert f"'{source_id}'" in sql
    assert "date '2026-11-17'" in sql
    assert "'banque_de_france'" not in sql
    assert "'bdf'" not in sql


def test_oecd_pre_2024_stays_public_protege():
    from asset_ia.akb.library.adapters.rss import parse_oecd

    payload = (FIXTURES / "oecd_pub.rss").read_text(encoding="utf-8")
    payload = payload.replace(
        "Thu, 15 Jan 2026 00:00:00 GMT",
        "Wed, 15 Jan 2020 00:00:00 GMT",
    )
    record = parse_oecd(payload)
    assert record["license_class"] == "public_protege"
