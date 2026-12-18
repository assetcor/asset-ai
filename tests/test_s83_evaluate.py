"""S8.3 — métriques F12.6 vs baseline, même horizon, enveloppe rattachée."""

from datetime import date, timedelta

import pytest

from asset_ia.aqe.f12.metrics import interval_hit, mae, rmse, skill_mae
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.evaluate import compare_forecasts, evaluate_forecast
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from test_s81_forecasts import START, _fields, _system


def test_mae_rmse_skill_closed_forms():
    assert str(mae("4", "1")) == "3"
    assert str(rmse(["4"], ["1"])) == "3"
    assert str(skill_mae("4", "1", "3")) == "-2"
    assert str(skill_mae("4", "4", "3")) == "1"


def test_interval_hit_is_inclusive():
    assert interval_hit("4", "1", "5") is True
    assert interval_hit("0", "1", "5") is False


def test_skill_without_baseline_error_is_refused():
    with pytest.raises(AssetError) as caught:
        skill_mae("1", "1", "1")
    assert caught.value.code == INPUT_INVALID


def test_evaluation_attaches_envelope_to_outcome():
    system, manifest_id = _system()
    recorded = system.handle(
        build_message(
            message_type="gov.forecast.record",
            message_id=new_object_id("msg-", now=START),
            task_id="task-8301",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(manifest_id, prediction={"value": "1", "unit": "1"}, baseline={"kind": "naive", "value": "3", "unit": "1"}),
        )
    )
    forecast_id = recorded["payload"]["object_id"]
    system.clock.moment = START + timedelta(hours=24)
    system.governance.register_source(
        actor="orchestrator",
        source_id="fixture_macro",
        name="Fixture macro",
        provider_kind="donnees",
        tier=3,
        access_method="manuel",
        auth_required=False,
        key_ref=None,
        rate_limit_note="instantané local de test",
        license_class="interne",
        terms_checked_on=date(2026, 11, 18),
    )
    snap = system.source_data.ingest(
        actor="source_data",
        source_id="fixture_macro",
        series_ref="TEST.OBS",
        unit="1",
        as_of="2026-11-19T10:00:00Z",
        observations=[{"period": "2026-11-19", "value": "4"}],
        quality={"gaps": [], "breaks": [], "treatments": []},
    )
    system.handle(
        build_message(
            message_type="gov.forecast.outcome",
            message_id=new_object_id("msg-", now=system.clock.now()),
            task_id="task-8301",
            sent_at="2026-11-19T10:00:00Z",
            sender="source_data",
            payload={
                "forecast_id": forecast_id,
                "observed_at": "2026-11-19T10:00:00Z",
                "observed": {"value": "4", "unit": "1"},
                "data_source": {
                    "source": "fixture_macro",
                    "as_of": snap["as_of"],
                    "snapshot_id": snap["snapshot_id"],
                },
            },
        )
    )
    envelope = evaluate_forecast(system.engine, forecast_id, task_id="task-8301")
    assert envelope["result"]["value"] == "-2"
    outcome = system.governance.outcomes[forecast_id]
    assert outcome["evaluation"]["result"]["value"] == "-2"
    assert outcome["evaluated_with"][0]["method_id"] == "f12.metrics.skill_mae"


def test_models_on_different_horizons_are_not_compared():
    system, manifest_id = _system()
    first = system.governance.record_forecast(
        actor="aqe",
        target="serietest",
        variable_definition="grandeur de test",
        horizon_hours=24,
        due_at=START + timedelta(hours=24),
        prediction_kind="valeur",
        prediction={"value": "1", "unit": "1"},
        baseline={"kind": "naive", "value": "1", "unit": "1"},
        method_refs=[{"method_id": "f10.describe.quantile", "version": "0.1"}],
        inputs_manifest_id=manifest_id,
        model_info={"name": "aqe", "version": "0.1"},
        limits="cas",
        created_by="aqe",
    )
    second = system.governance.record_forecast(
        actor="aqe",
        target="serietestb",
        variable_definition="grandeur de test",
        horizon_hours=48,
        due_at=START + timedelta(hours=48),
        prediction_kind="valeur",
        prediction={"value": "1", "unit": "1"},
        baseline={"kind": "naive", "value": "1", "unit": "1"},
        method_refs=[{"method_id": "f10.describe.quantile", "version": "0.1"}],
        inputs_manifest_id=manifest_id,
        model_info={"name": "aqe", "version": "0.1"},
        limits="cas",
        created_by="aqe",
    )
    with pytest.raises(AssetError) as caught:
        compare_forecasts(system.governance, [first, second])
    assert caught.value.code == PRECONDITION_FAILED
