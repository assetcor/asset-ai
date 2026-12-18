import json
from copy import deepcopy
from pathlib import Path

from asset_ia.akb.asset_play.ingest import ingest_play_payload
from asset_ia.akb.asset_play.mapper import map_play_snapshot, reject_player_keys
from asset_ia.akb.asset_play.report import i17_gap, validate_report
from asset_ia.akb.asset_play.store import FileArchive
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError


def _snapshot() -> dict:
    path = Path("tests/fixtures/play_snapshot_aai_v3.json")
    return json.loads(path.read_text(encoding="utf-8"))


def test_player_keys_are_refused():
    payload = {"subject_id": "should-not-pass"}
    try:
        reject_player_keys(payload)
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("clé de joueur acceptée")


def test_map_play_snapshot_validates():
    report = map_play_snapshot(_snapshot(), kind="essai")
    validate_report(report)
    assert report["report_id"] == "apr-aai-20261021-v3"
    assert report["snapshot"]["simulated"] is True
    assert report["snapshot"]["capital_bench_subjects"] == 20
    assert report["snapshot"]["portfolios"] == 19
    assert report["snapshot"]["subjects"] == 10
    assert i17_gap(report)["explained"] is True


def test_missing_archive_counts_is_refused():
    payload = _snapshot()
    del payload["archive_counts"]
    try:
        map_play_snapshot(payload, kind="essai")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "archive_counts" in error.cause
    else:
        raise AssertionError("counts absents acceptés")


def test_ingest_is_idempotent(tmp_path):
    archive = FileArchive(tmp_path)
    first = ingest_play_payload(_snapshot(), kind="essai", archive=archive)
    second = ingest_play_payload(_snapshot(), kind="essai", archive=archive)
    assert first["hash"] == second["hash"]
    assert len(list(tmp_path.glob("apr-*.json"))) == 1


def test_published_uses_send_date():
    report = map_play_snapshot(
        _snapshot(),
        kind="publie",
        sent_at="2026-11-16T19:00:00Z",
    )
    validate_report(report)
    assert report["report_id"] == "apr-aai-20261116-v3"
    assert report["kind"] == "publie"
    assert report["sent_at"] == "2026-11-16T19:00:00Z"


def test_ingest_keeps_render(tmp_path):
    archive = FileArchive(tmp_path)
    ingest_play_payload(
        _snapshot(),
        kind="essai",
        render={"format": "texte", "content": "730 trades, achats 509"},
        archive=archive,
    )
    assert "730 trades" in (tmp_path / "apr-aai-20261021-v3.texte").read_text(encoding="utf-8")


def test_player_row_in_snapshot_blocks_ingest():
    payload = deepcopy(_snapshot())
    payload["figures"]["profile_id"] = "leak"
    try:
        ingest_play_payload(payload, kind="essai")
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("ligne de joueur archivée")
