from asset_ia.akb.asset_play.backlog import Backlog, CATALOG, items_for_result, results_lacking
from asset_ia.akb.asset_play.report import load_aai_v3, validate_report
from asset_ia.akb.asset_play.store import FileArchive
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError


def test_ck04_every_non_etabli_has_a_backlog_item():
    report = load_aai_v3()
    validate_report(report)
    lacking = results_lacking(report)
    keys = {row["key"] for row in lacking}
    assert keys == {
        "gains_realisables",
        "reactions",
        "risque",
        "rang",
        "signal_bitcoin",
        "medianes_collectives",
        "deplacement_hebdo",
    }
    assert all(row["backlog_id"] for row in lacking)
    assert all(row["reason"] for row in lacking)


def test_catalog_covers_dated_captures_from_the_spec():
    ids = {item["backlog_id"] for item in CATALOG}
    assert {
        "cours_avant_decision",
        "cours_positions_ouvertes",
        "lignes_cash_par_decision",
        "rang_date",
        "recompenses",
        "defis",
    }.issubset(ids)


def test_reactions_depend_on_prices_before_trades():
    items = items_for_result("reactions")
    assert "cours_avant_decision" in {item["backlog_id"] for item in items}


def test_first_dated_reward_is_recorded():
    register = Backlog()
    stored = register.record_capture(
        {
            "backlog_id": "recompenses",
            "observed_at": "2026-11-16T12:00:00Z",
            "source": "asset_play_event",
            "payload": {"event": "recompense"},
        }
    )
    assert stored["observed_at"] == "2026-11-16T12:00:00Z"
    assert stored["backlog_id"] == "recompenses"
    assert register.items["recompenses"]["status"] == "en_cours"
    assert register.captures[stored["hash"]]["payload"]["event"] == "recompense"


def test_capture_without_date_is_refused():
    register = Backlog()
    try:
        register.record_capture(
            {
                "backlog_id": "rang_date",
                "source": "asset_play_event",
                "payload": {"event": "rang"},
            }
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("capture sans date acceptée")


def test_ap05_snapshot_is_not_a_substitute_for_history():
    register = Backlog()
    try:
        register.record_capture(
            {
                "backlog_id": "cours_avant_decision",
                "observed_at": "2026-10-21T08:17:12Z",
                "source": "snapshot",
                "payload": {"price_points": 393},
            }
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "AP-05" in error.cause
    else:
        raise AssertionError("reconstitution depuis la copie acceptée")


def test_player_keys_in_capture_are_refused():
    register = Backlog()
    try:
        register.record_capture(
            {
                "backlog_id": "defis",
                "observed_at": "2026-11-16T12:00:00Z",
                "source": "asset_play_event",
                "payload": {"event": "defi", "subject_id": "leak"},
            }
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("capture avec clé de joueur acceptée")


def test_effectif_is_not_a_dated_capture():
    register = Backlog()
    try:
        register.record_capture(
            {
                "backlog_id": "effectif_30_sujets",
                "observed_at": "2026-11-16T12:00:00Z",
                "source": "asset_play_event",
                "payload": {"event": "effectif"},
            }
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("seuil d'effectif enregistré comme capture")


def test_capture_is_idempotent():
    register = Backlog()
    payload = {
        "backlog_id": "defis",
        "observed_at": "2026-11-16T18:00:00Z",
        "source": "asset_play_event",
        "payload": {"event": "defi"},
    }
    first = register.record_capture(payload)
    second = register.record_capture(payload)
    assert first["hash"] == second["hash"]
    assert len(register.captures) == 1


def test_archive_keeps_dated_captures(tmp_path):
    archive = FileArchive(tmp_path)
    archive.deposit(load_aai_v3())
    archive.backlog.record_capture(
        {
            "backlog_id": "rang_date",
            "observed_at": "2026-11-17T08:00:00Z",
            "source": "asset_play_event",
            "payload": {"event": "rang"},
        }
    )
    reloaded = FileArchive(tmp_path)
    assert "rang_date" in reloaded.backlog.captures_by_item()
    assert reloaded.backlog.items["rang_date"]["status"] == "en_cours"


def test_etabli_has_no_backlog_item():
    assert items_for_result("volume") == ()
