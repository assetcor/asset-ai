"""S8.2 — observation à l'échéance, vintage disponible, pas de série révisée."""

from datetime import date, timedelta

import pytest

from asset_ia.errors import PRECONDITION_FAILED, AssetError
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


def test_observation_before_due_at_is_refused():
    system, manifest_id = _system()
    recorded = system.handle(
        build_message(
            message_type="gov.forecast.record",
            message_id=new_object_id("msg-", now=START),
            task_id="task-8201",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(manifest_id),
        )
    )
    _register_source(system)
    snap = system.source_data.ingest(
        actor="source_data",
        source_id="fixture_macro",
        series_ref="TEST.OBS",
        unit="1",
        as_of="2026-11-18T10:00:00Z",
        observations=[{"period": "2026-11-18", "value": "1"}],
        quality={"gaps": [], "breaks": [], "treatments": []},
    )
    with pytest.raises(AssetError) as caught:
        system.handle(
            build_message(
                message_type="gov.forecast.outcome",
                message_id=new_object_id("msg-", now=START),
                task_id="task-8201",
                sent_at="2026-11-18T10:00:00Z",
                sender="source_data",
                payload={
                    "forecast_id": recorded["payload"]["object_id"],
                    "observed_at": "2026-11-18T10:00:00Z",
                    "observed": {"value": "1", "unit": "1"},
                    "data_source": {
                        "source": "fixture_macro",
                        "as_of": snap["as_of"],
                        "snapshot_id": snap["snapshot_id"],
                    },
                },
            )
        )
    assert caught.value.code == PRECONDITION_FAILED


def test_revised_vintage_after_observation_is_refused():
    system, manifest_id = _system()
    recorded = system.handle(
        build_message(
            message_type="gov.forecast.record",
            message_id=new_object_id("msg-", now=START),
            task_id="task-8202",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(manifest_id),
        )
    )
    system.clock.moment = START + timedelta(hours=24)
    _register_source(system)
    snap = system.source_data.ingest(
        actor="source_data",
        source_id="fixture_macro",
        series_ref="TEST.OBS",
        unit="1",
        as_of="2026-11-20T00:00:00Z",
        observations=[{"period": "2026-11-20", "value": "1"}],
        quality={"gaps": [], "breaks": [], "treatments": []},
    )
    with pytest.raises(AssetError) as caught:
        system.handle(
            build_message(
                message_type="gov.forecast.outcome",
                message_id=new_object_id("msg-", now=system.clock.now()),
                task_id="task-8202",
                sent_at="2026-11-19T10:00:00Z",
                sender="source_data",
                payload={
                    "forecast_id": recorded["payload"]["object_id"],
                    "observed_at": "2026-11-19T10:00:00Z",
                    "observed": {"value": "1", "unit": "1"},
                    "data_source": {
                        "source": "fixture_macro",
                        "as_of": snap["as_of"],
                        "snapshot_id": snap["snapshot_id"],
                    },
                },
            )
        )
    assert caught.value.code == PRECONDITION_FAILED


def test_snapshot_at_due_date_is_recorded():
    system, manifest_id = _system()
    _register_source(system)
    snapshot = system.source_data.ingest(
        actor="source_data",
        source_id="fixture_macro",
        series_ref="TEST.OBS",
        unit="1",
        as_of="2026-11-19T10:00:00Z",
        observations=[{"period": "2026-11-19", "value": "1"}],
        quality={"gaps": [], "breaks": [], "treatments": []},
    )
    recorded = system.handle(
        build_message(
            message_type="gov.forecast.record",
            message_id=new_object_id("msg-", now=START),
            task_id="task-8203",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(manifest_id),
        )
    )
    system.clock.moment = START + timedelta(hours=24)
    reply = system.handle(
        build_message(
            message_type="gov.forecast.outcome",
            message_id=new_object_id("msg-", now=system.clock.now()),
            task_id="task-8203",
            sent_at="2026-11-19T10:00:00Z",
            sender="source_data",
            payload={
                "forecast_id": recorded["payload"]["object_id"],
                "observed_at": "2026-11-19T10:00:00Z",
                "observed": {"value": "1", "unit": "1"},
                "data_source": {
                    "source": "fixture_macro",
                    "as_of": "2026-11-19T10:00:00Z",
                    "snapshot_id": snapshot["snapshot_id"],
                },
            },
        )
    )
    assert reply["payload"]["accepted"] is True
    outcome = system.governance.outcomes[recorded["payload"]["object_id"]]
    assert outcome["data_source"]["snapshot_id"] == snapshot["snapshot_id"]
    with pytest.raises(AssetError) as caught:
        system.governance.amend_outcome(recorded["payload"]["object_id"])
    assert caught.value.code == PRECONDITION_FAILED


def test_reconstructed_snapshot_is_refused_as_outcome():
    system, manifest_id = _system()
    _register_source(system)
    try:
        system.source_data.ingest(
            actor="source_data",
            source_id="fixture_macro",
            series_ref="TEST.FILL",
            unit="1",
            as_of="2026-11-19T10:00:00Z",
            observations=[{"period": "2026-11-19", "value": "1"}],
            quality={"gaps": [], "breaks": [], "treatments": ["interpolate"]},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("instantané interpolé accepté")
