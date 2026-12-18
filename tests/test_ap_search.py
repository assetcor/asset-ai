from copy import deepcopy

from asset_ia.akb.asset_play.ingest import ingest_play_payload
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.asset_play.search import ResultIndex
from asset_ia.akb.asset_play.store import AssetPlayArchive, FileArchive
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError


def _index_aai() -> ResultIndex:
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    return archive.index


def test_t10_median_trades_21_octobre():
    hit = _index_aai().search("médiane de trades par sujet au 21 octobre")
    assert hit["value"] == 9
    assert hit["level"] == "etabli"
    assert hit["level_label"] == "Établi"
    assert hit["n"] == 10
    assert hit["unit"] == "sujet"
    assert hit["report_id"] == "apr-aai-20261021-v3"
    assert hit["snapshot_id"] == "apc-20261021-1017"
    assert hit["copy_date"] == "2026-10-21"
    assert hit["simulated"] is True
    assert hit["allowed_reading"]
    assert hit["forbidden_reading"]


def test_t10_accepts_year_and_folded_accents():
    hit = _index_aai().search("mediane de trades par sujet au 21 octobre 2026")
    assert hit["value"] == 9


def test_lookup_reads_structured_value_not_statement():
    index = ResultIndex()
    index.add_row(
        {
            "report_id": "apr-aai-20261021-v3",
            "kind": "essai",
            "snapshot_id": "apc-20261021-1017",
            "copy_date": "2026-10-21",
            "simulated": True,
            "key": "trades_par_sujet",
            "level": "etabli",
            "unit": "sujet",
            "n": 10,
            "value": {"mean": 73, "median": 9, "max": 497},
            "statement": "Moyenne 1, mediane 2, maximum 3",
            "allowed_reading": "decrit cette copie",
            "forbidden_reading": "la moyenne decrit l'activite habituelle",
        }
    )
    hit = index.search("médiane de trades par sujet au 21 octobre")
    assert hit["value"] == 9
    assert hit["value"] != 2


def test_mean_is_not_returned_for_median_query():
    hit = _index_aai().search("médiane de trades par sujet au 21 octobre")
    assert hit["value"] != 73
    assert hit["field"] == "median"


def test_unknown_date_is_refused():
    try:
        _index_aai().search("médiane de trades par sujet au 1 janvier 2020")
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("date absente acceptée")


def test_bare_median_is_ambiguous():
    try:
        _index_aai().search("médiane au 21 octobre")
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
    else:
        raise AssertionError("médiane nue acceptée")


def test_unknown_phrase_is_refused():
    try:
        _index_aai().search("combien ils ont tradé habituellement")
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("phrase libre acceptée")


def test_two_reports_same_day_are_ambiguous():
    first = load_aai_v3()
    second = deepcopy(first)
    second["report_id"] = "apr-aai-20261021-v3b"
    second["hash"] = "other"
    index = ResultIndex()
    index.index_report(first)
    index.index_report(second)
    try:
        index.search("médiane de trades par sujet au 21 octobre")
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
    else:
        raise AssertionError("deux rapports le même jour acceptés")


def test_non_etabli_filter_keeps_reasons():
    rows = _index_aai().filter_results(level="non_etabli", copy_date="2026-10-21")
    assert len(rows) == 7
    assert {row["key"] for row in rows} == {
        "gains_realisables",
        "reactions",
        "risque",
        "rang",
        "signal_bitcoin",
        "medianes_collectives",
        "deplacement_hebdo",
    }
    assert all(row["reason"] for row in rows)
    assert all(row["level"] == "non_etabli" for row in rows)


def test_ingest_then_search(tmp_path):
    import json
    from pathlib import Path

    snapshot = json.loads(Path("tests/fixtures/play_snapshot_aai_v3.json").read_text(encoding="utf-8"))
    archive = FileArchive(tmp_path)
    ingest_play_payload(snapshot, kind="essai", archive=archive)
    hit = archive.index.search("médiane de trades par sujet au 21 octobre")
    assert hit["value"] == 9
    assert hit["n"] == 10
    assert hit["report_id"] == "apr-aai-20261021-v3"
