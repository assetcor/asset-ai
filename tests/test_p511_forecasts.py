"""Partie 5.11 — observation Source Data à l'échéance ; enveloppe F12.6 rattachée."""

from datetime import date, timedelta

from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.evaluate import evaluate_forecast
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from test_s81_forecasts import START, _fields, _system


def _register_source(system):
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


def _snapshot(system, *, as_of="2026-11-19T10:00:00Z", value="4"):
    _register_source(system)
    return system.source_data.ingest(
        actor="source_data",
        source_id="fixture_macro",
        series_ref="TEST.OBS",
        unit="1",
        as_of=as_of,
        observations=[{"period": "2026-11-19", "value": value}],
        quality={"gaps": [], "breaks": [], "treatments": []},
    )


def test_outcome_without_snapshot_is_refused():
    system, manifest_id = _system()
    recorded = system.handle(
        build_message(
            message_type="gov.forecast.record",
            message_id=new_object_id("msg-", now=START),
            task_id="task-5111",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(manifest_id),
        )
    )
    system.clock.moment = START + timedelta(hours=24)
    try:
        system.handle(
            build_message(
                message_type="gov.forecast.outcome",
                message_id=new_object_id("msg-", now=system.clock.now()),
                task_id="task-5111",
                sent_at="2026-11-19T10:00:00Z",
                sender="source_data",
                payload={
                    "forecast_id": recorded["payload"]["object_id"],
                    "observed_at": "2026-11-19T10:00:00Z",
                    "observed": {"value": "4", "unit": "1"},
                    "data_source": {
                        "source": "fixture_macro",
                        "as_of": "2026-11-19T10:00:00Z",
                    },
                },
            )
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "instantané" in error.cause
    else:
        raise AssertionError("observation sans instantané Source Data acceptée")


def test_evaluation_envelope_pins_snapshot_hash():
    system, manifest_id = _system()
    snap = _snapshot(system)
    recorded = system.handle(
        build_message(
            message_type="gov.forecast.record",
            message_id=new_object_id("msg-", now=START),
            task_id="task-5112",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(
                manifest_id,
                prediction={"value": "1", "unit": "1"},
                baseline={"kind": "naive", "value": "3", "unit": "1"},
            ),
        )
    )
    forecast_id = recorded["payload"]["object_id"]
    system.clock.moment = START + timedelta(hours=24)
    system.handle(
        build_message(
            message_type="gov.forecast.outcome",
            message_id=new_object_id("msg-", now=system.clock.now()),
            task_id="task-5112",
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
    envelope = evaluate_forecast(system.engine, forecast_id, task_id="task-5112")
    used = envelope["inputs_used"][0]
    assert used["object_id"] == snap["snapshot_id"]
    assert used["hash"] == snap["content_hash"]
    assert used["source"] == "fixture_macro"
    assert envelope["method_id"] == "f12.metrics.skill_mae"
    assert system.governance.outcomes[forecast_id]["evaluation"]["run_id"] == envelope["run_id"]
    assert system.governance.outcomes[forecast_id]["data_source"].get("hash") == snap["content_hash"]
