"""Partie 6.5 — carte des tables : rien de manquant n'est silencieux."""

import re
from pathlib import Path

from asset_ia.contracts import load_json, repo_root


CREATE_TABLE = re.compile(r"create table\s+([a-z][a-z0-9_.]*)", re.I)


def _sql_tables() -> set[str]:
    found = set()
    folder = repo_root() / "akb" / "migrations"
    for path in sorted(folder.glob("*.sql")):
        text = path.read_text(encoding="utf-8")
        for match in CREATE_TABLE.finditer(text):
            found.add(match.group(1))
    return found


def test_guide_6_5_tables_are_mapped_or_declared_missing():
    payload = load_json("table_map_6_5.v1.json")
    rows = payload["guide_tables"]
    assert [item["guide"] for item in rows] == [
        "gov_objects",
        "gov_relations",
        "gov_runs",
        "gov_event_log",
        "gov_manifests",
        "gov_forecasts",
        "gov_forecast_outcomes",
        "gov_sources",
        "gov_skills",
        "gov_embedding_models",
        "ap_snapshots",
        "ap_protocols",
        "ap_studies",
        "ap_reports",
        "ap_results",
        "ap_renders",
        "ap_checks",
        "ap_deliveries",
        "ap_backlog",
        "ar_sources",
        "ar_documents",
        "ar_document_versions",
        "ar_passages",
        "ar_extracted_tables",
        "ar_internal_studies",
        "ar_relations",
        "ar_divergences",
        "ar_ingestion_jobs",
        "ck_items",
        "ck_item_versions",
        "ck_evidence",
        "ck_reviews",
        "ck_relations",
        "ck_aliases",
        "ck_revalidation_queue",
        "aqe.methods",
        "aqe.preconditions",
        "sd_datasets",
        "sd_snapshots",
    ]
    created = _sql_tables()
    assert "ar_sources" not in created
    assert "ar_ingestion_jobs" not in created
    for item in rows:
        if item["sql"] is None:
            assert item.get("gap"), item["guide"]
            continue
        assert item["sql"] in created, item


def test_migration_tables_are_guide_or_declared_extras():
    payload = load_json("table_map_6_5.v1.json")
    expected = {item["sql"] for item in payload["guide_tables"] if item["sql"]}
    extras = {item["sql"] for item in payload["sql_extras"]}
    created = _sql_tables()
    assert created == expected | extras


def test_no_ar_sources_table_file():
    folder = Path(repo_root() / "akb" / "migrations")
    for path in folder.glob("*.sql"):
        assert "create table ar_sources" not in path.read_text(encoding="utf-8")
        assert "create table ar.sources" not in path.read_text(encoding="utf-8")
