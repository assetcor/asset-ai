from copy import deepcopy

from asset_ia.akb.asset_play.entry import admit_play_snapshot, admit_report
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.errors import PRECONDITION_FAILED, AssetError


def _render(report: dict) -> str:
    trades = report["snapshot"]["trades"]
    buys = report["results"][0]["value"]["buys"]
    return f"{trades} trades, achats {buys}"


def test_t8_window_sum_mismatch_is_refused():
    report = load_aai_v3()
    report["protocol"]["window_trades"] = [1, 2, 3, 4]
    try:
        admit_report(report, _render(report))
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "I1" in error.cause
    else:
        raise AssertionError("T8 : somme des fenêtres acceptée")


def test_t11_text_disagrees_with_json_is_blocked():
    report = load_aai_v3()
    text = _render(report).replace(str(report["snapshot"]["trades"]), "731")
    try:
        admit_report(report, text)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-09" in error.cause
    else:
        raise AssertionError("T11 : texte contradictoire accepté")


def test_t12_copy_after_send_is_refused():
    report = load_aai_v3()
    report["sent_at"] = "2026-10-21T08:00:00Z"
    try:
        admit_report(report, _render(report))
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "T12" in error.cause
    else:
        raise AssertionError("T12 : copie postérieure à l'envoi acceptée")


def test_matching_render_is_admitted():
    report = load_aai_v3()
    admit_report(report, _render(report))


def test_send_is_blocked_when_snapshot_windows_break():
    payload = {
        "schema_version": "report-snapshot-v3",
        "copy_finished_at": "2026-10-21T08:17:12Z",
        "figures": {"market_trades": 730},
        "cohort_window_trades": [129, 98, 278, 224],
    }
    try:
        admit_play_snapshot(
            payload,
            sent_at="2026-11-16T19:00:00Z",
            render_text="730 trades",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "T8" in error.cause
    else:
        raise AssertionError("envoi autorisé malgré I1")
