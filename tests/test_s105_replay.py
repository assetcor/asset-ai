"""S10.5 — rejeu d’un manifeste. T-GV-07 ; GV-15 ; GV-16."""

from datetime import datetime, timedelta, timezone

from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.forecasts.btc24h import run_case, synthetic_prices
from asset_ia.governance.replay import object_at, replay_forecast, replay_manifest
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
DOC = "doc-2026-000123"


def _system():
    system = AssetIA(Clock(START), allow_test_sources=True)
    system.governance.register_object(
        actor="source_adapter",
        object_id=DOC,
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    return system


def test_tgv07_replay_finds_same_versions_and_same_interval():
    system = _system()
    task_id = new_object_id("task-", now=START)
    prices = synthetic_prices()
    result = run_case(system, task_id=task_id, end_price=prices[-1])
    forecast = system.governance.forecasts[result["forecast_id"]]
    replayed = replay_manifest(system.governance, forecast["inputs_manifest_id"])
    assert replayed["items"] == system.governance.reproduce(forecast["inputs_manifest_id"])
    compared = replay_forecast(system, result["forecast_id"])
    assert compared["prediction"] == forecast["prediction"]
    assert compared["match"] is True


def test_gv15_replay_refuses_unpinned_drift():
    system = _system()
    task_id = new_object_id("task-", now=START)
    result = run_case(system, task_id=task_id, end_price=synthetic_prices()[-1])
    forecast = system.governance.forecasts[result["forecast_id"]]
    snap_id = result["start_snapshot_id"]
    system.governance.objects[snap_id]["version_label"] = "2"
    try:
        replay_manifest(system.governance, forecast["inputs_manifest_id"])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("dérive de version rejouée")


def test_gv16_object_at_manifest_as_of():
    system = _system()
    task_id = new_object_id("task-", now=START)
    result = run_case(system, task_id=task_id, end_price=synthetic_prices()[-1])
    forecast = system.governance.forecasts[result["forecast_id"]]
    manifest = system.governance.manifests[forecast["inputs_manifest_id"]]
    found = object_at(system.governance, result["start_snapshot_id"], manifest["as_of"])
    assert found["version"] == "1"
    try:
        object_at(
            system.governance,
            result["start_snapshot_id"],
            START - timedelta(days=1),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("objet futur visible à une date antérieure")


def test_replay_refuses_tampered_snapshot():
    system = _system()
    task_id = new_object_id("task-", now=START)
    result = run_case(system, task_id=task_id, end_price=synthetic_prices()[-1])
    snap = system.source_data.snapshots[result["start_snapshot_id"]]
    snap["observations"] = list(snap["observations"]) + [
        {"period": "2099-01-01", "value": "1"}
    ]
    try:
        replay_forecast(system, result["forecast_id"])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("instantané altéré rejoué")
