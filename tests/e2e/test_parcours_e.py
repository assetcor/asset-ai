"""Parcours E — Bitcoin 24 h. Guide partie 4. ADR-0017. Pas de cours de marché."""

from datetime import datetime, timedelta, timezone

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.forecasts.btc24h import (
    ANCHOR_HOUR_UTC,
    SOURCE_ID,
    TARGET,
    VARIABLE,
    aggregate_evaluations,
    refuse_remote_fetch,
    run_parcours_e,
    synthetic_prices,
)
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA


START = datetime(2026, 11, 18, ANCHOR_HOUR_UTC, 0, tzinfo=timezone.utc)
LESSON_KEY = "ck.forecast.btc24h_fixture_limit"


def _system():
    gov = Governance(Clock(START), allow_test_sources=True)
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    system = AssetIA(library=library, knowledge=knowledge)
    system.governance.register_object(
        actor="source_adapter",
        object_id="doc-2026-000123",
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    return system


def test_remote_fetch_refused():
    try:
        refuse_remote_fetch()
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("HTTP Bitcoin accepté")


def test_eleven_steps_on_fixture_without_market_price():
    system = _system()
    task_id = new_object_id("task-", now=START)
    prices = synthetic_prices()
    result = run_parcours_e(system, task_id=task_id, end_price=prices[-1])
    gov = system.governance
    forecast = gov.forecasts[result["forecast_id"]]
    assert result["heartbeat"]["details"]["task"] == "btc24h_loop"
    assert forecast["target"] == TARGET
    assert forecast["variable_definition"] == VARIABLE
    assert forecast["prediction_kind"] == "intervalle"
    assert forecast["baseline"]["value"] == "0"
    assert forecast["inputs_manifest_id"] in gov.manifests
    assert forecast["row_hash"]
    assert result["evaluation"]["method_id"] == "f12.metrics.interval_hit"
    assert gov.outcomes[result["forecast_id"]]["observed"]["value"] == result["realized"]
    assert result["aggregate"]["error"]["code"] == INSUFFICIENT_DATA
    assert system.knowledge.items[LESSON_KEY]["status"] == "candidate"
    try:
        gov.amend_forecast(result["forecast_id"], prediction={"low": "0"})
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("prévision modifiée")
    gov.verify_forecasts()
    assert gov.sources[SOURCE_ID]["is_test"] is True
    assert "btc24h_loop" not in system.watch.missing()


def test_missing_observed_price_is_insufficient_without_fill():
    system = _system()
    task_id = new_object_id("task-", now=START)
    try:
        run_parcours_e(system, task_id=task_id, end_price=None)
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
    else:
        raise AssertionError("prix manquant comblé")
    assert system.governance.forecasts
    assert system.governance.outcomes == {}


def test_aggregate_one_forecast_does_not_conclude():
    system = _system()
    try:
        aggregate_evaluations(system.governance)
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
    else:
        raise AssertionError("conclusion sans effectif")
    system.watch.beat("btc24h_loop", items_processed=0, note="dry")
    system.governance.clock.advance(timedelta(hours=25))
    alerts = system.watch.raise_missing_alerts()
    assert any(item["task"] == "btc24h_loop" for item in alerts)
