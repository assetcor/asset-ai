from copy import deepcopy
from pathlib import Path

from asset_ia.akb.asset_play.report import i17_gap, invariant_failures, load_aai_v3, validate_report
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.errors import OUT_OF_DOMAIN, PRECONDITION_FAILED
from asset_ia.ids import require_id


def test_aai_v3_validates_and_keeps_eighteen_results():
    report = load_aai_v3()
    validate_report(report)
    require_id(report["report_id"], "apr-")
    require_id(report["snapshot"]["snapshot_id"], "apc-")
    assert report["kind"] == "essai"
    assert len(report["parts"]) == 12
    assert len(report["results"]) == 18
    assert report["protocol"]["quantile"]["type"] == 7


def test_invariants_i1_to_i16_pass_on_aai_v3():
    assert invariant_failures(load_aai_v3()) == []


def test_i17_documents_three_game_populations():
    gap = i17_gap(load_aai_v3())
    assert gap["capital_bench_subjects"] == 20
    assert gap["portfolios"] == 19
    assert gap["trading_subjects"] == 10
    assert gap["explained"] is True
    assert "validation_runs" in gap["note"]


def test_broken_window_sum_is_refused():
    from asset_ia.errors import AssetError

    report = load_aai_v3()
    report["protocol"]["window_trades"] = [1, 2, 3, 4]
    try:
        validate_report(report)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "I1" in error.cause
    else:
        raise AssertionError("somme des fenêtres acceptée à tort")


def test_t1_ingest_aai_v3():
    archive = AssetPlayArchive()
    stored = archive.deposit(load_aai_v3())
    assert stored["report_id"] == "apr-aai-20261021-v3"
    assert len(stored["results"]) == 18
    assert len(stored["parts"]) == 12
    assert stored["status"] == "essai"
    assert stored["hash"]


def test_t2_reingest_is_idempotent():
    archive = AssetPlayArchive()
    first = archive.deposit(load_aai_v3())
    second = archive.deposit(load_aai_v3())
    assert first["hash"] == second["hash"]
    assert len(archive.by_id) == 1
    assert len(archive.by_hash) == 1


def test_t3_published_report_cannot_be_rewritten():
    archive = AssetPlayArchive()
    report = load_aai_v3()
    report["report_id"] = "apr-aai-20261026-v3"
    report["kind"] = "publie"
    report["status"] = "publie"
    archive.deposit(report)
    mutated = deepcopy(report)
    mutated["results"][0]["statement"] = "chiffre alteré"
    try:
        archive.deposit(mutated)
    except Exception as error:
        from asset_ia.errors import AssetError

        assert isinstance(error, AssetError)
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("rapport publié modifié")


def test_migration_enables_rls_on_ap_tables():
    sql = Path("akb/migrations/0003_ap_reports.sql").read_text(encoding="utf-8")
    sql += Path("akb/migrations/0004_ap_deposit.sql").read_text(encoding="utf-8")
    sql += Path("akb/migrations/0006_ap_backlog_captures.sql").read_text(encoding="utf-8")
    tables = [
        "ap.snapshots",
        "ap.protocols",
        "ap.studies",
        "ap.results",
        "ap.reports",
        "ap.renders",
        "ap.checks",
        "ap.deliveries",
        "ap.backlog",
        "ap.links",
        "ap.intake",
        "ap.captures",
    ]
    for table in tables:
        assert f"create table {table} " in sql
        assert f"alter table {table} enable row level security;" in sql
        assert f"alter table {table} force row level security;" in sql
    assert "OUT_OF_DOMAIN objet immuable" in sql
    # AP-02 : rapport publié immuable ; nouvelle version, pas d'écrasement.
    assert "donnees_joueurs" not in sql
    assert "ap_deposit_report" in sql
    assert "ap_deposit_intake" in sql
