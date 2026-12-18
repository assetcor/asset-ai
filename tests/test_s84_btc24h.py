"""S8.4 — boucle Bitcoin 24 h. ADR-0017 (remplace ADR-0014)."""

from datetime import datetime, timezone

import pytest

from asset_ia.aqe.f1.returns import log_return
from asset_ia.aqe.money import decimal
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.forecasts.btc24h import (
    ANCHOR_HOUR_UTC,
    SOURCE_ID,
    TARGET,
    VARIABLE,
    refuse_remote_fetch,
    run_case,
    synthetic_prices,
)
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA


START = datetime(2026, 11, 18, ANCHOR_HOUR_UTC, 0, tzinfo=timezone.utc)


def _system(*, allow_test_sources=True):
    system = AssetIA(Clock(START), allow_test_sources=allow_test_sources)
    system.governance.register_object(
        actor="source_adapter",
        object_id="doc-2026-000123",
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    return system


def test_remote_bitcoin_fetch_is_refused():
    with pytest.raises(AssetError) as caught:
        refuse_remote_fetch()
    assert caught.value.code == PRECONDITION_FAILED


def test_loop_interval_from_history_not_example_width():
    system = _system()
    task_id = new_object_id("task-", now=START)
    prices = synthetic_prices()
    result = run_case(system, task_id=task_id, end_price=prices[-1])
    expected = str(log_return(decimal(prices[-2], "start"), decimal(prices[-1], "end")))
    assert result["realized"] == expected
    forecast = system.governance.forecasts[result["forecast_id"]]
    assert forecast["target"] == TARGET
    assert forecast["variable_definition"] == VARIABLE
    assert forecast["prediction_kind"] == "intervalle"
    prediction = forecast["prediction"]
    assert prediction["low"] == result["quantiles"]["0.1"]
    assert prediction["high"] == result["quantiles"]["0.9"]
    assert prediction["median"] == result["quantiles"]["0.5"]
    assert prediction["low"] != "-0.03"
    assert prediction["high"] != "0.03"
    assert forecast["baseline"]["value"] == "0"
    outcome = system.governance.outcomes[result["forecast_id"]]
    assert outcome["observed"]["value"] == expected
    assert result["evaluation"]["method_id"] == "f12.metrics.interval_hit"
    assert result["derived"]["signal"] in {"hausse", "baisse", "inchange"}
    assert result["derived"]["p_up"] is not None
    assert result["derived"]["implied_price"] is not None
    assert system.governance.sources[SOURCE_ID]["is_test"] is True


def test_missing_price_is_insufficient_data_without_fill():
    system = _system()
    task_id = new_object_id("task-", now=START)
    with pytest.raises(AssetError) as caught:
        run_case(system, task_id=task_id, end_price=None)
    assert caught.value.code == INSUFFICIENT_DATA
    assert system.governance.forecasts
    assert system.governance.outcomes == {}


def test_live_runtime_refuses_test_fixture():
    system = _system(allow_test_sources=False)
    task_id = new_object_id("task-", now=START)
    with pytest.raises(AssetError) as caught:
        run_case(system, task_id=task_id, end_price=synthetic_prices()[-1])
    assert caught.value.code == PRECONDITION_FAILED
