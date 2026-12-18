"""S8.1 — journal des prévisions : chaînage, immuabilité, horodatage serveur."""

from datetime import datetime, timedelta, timezone

import pytest

from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
DOC = "doc-2026-000123"


def _system():
    system = AssetIA(Clock(START))
    gov = system.governance
    gov.register_object(
        actor="source_adapter",
        object_id=DOC,
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    manifest_id = gov.create_manifest(
        actor="orchestrator",
        task_id="task-0041",
        as_of=START,
        items=[{"id": DOC, "version": "1", "module": "library"}],
        models=[{"name": "aqe", "role": "calcul"}],
    )
    return system, manifest_id


def _fields(manifest_id, **overrides):
    payload = {
        "target": "serietest",
        "variable_definition": "grandeur de test du journal",
        "horizon_hours": 24,
        "due_at": "2026-11-19T10:00:00Z",
        "prediction_kind": "valeur",
        "prediction": {"value": "1", "unit": "1"},
        "baseline": {"kind": "naive", "value": "1", "unit": "1"},
        "method_refs": [{"method_id": "f10.describe.quantile", "version": "0.1"}],
        "inputs_manifest_id": manifest_id,
        "model_info": {"name": "aqe", "version": "0.1"},
        "limits": "cas de test S8.1",
        "created_by": "aqe",
    }
    payload.update(overrides)
    return payload


def _store_args(manifest_id, **overrides):
    payload = _fields(manifest_id, **overrides)
    payload["due_at"] = START + timedelta(hours=24)
    return payload


def test_client_cannot_set_made_at():
    _system_unused, manifest_id = _system()
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="gov.forecast.record",
            message_id="msg-20261118-100000",
            task_id="task-8101",
            sent_at="2026-11-18T10:00:00Z",
            sender="aqe",
            payload=_fields(manifest_id, made_at="2020-01-01T00:00:00Z"),
        )
    assert caught.value.code == INPUT_INVALID


def test_chain_links_two_forecasts_and_detects_tampering():
    system, manifest_id = _system()
    gov = system.governance
    first = gov.record_forecast(actor="aqe", **_store_args(manifest_id))
    second = gov.record_forecast(
        actor="aqe",
        **_store_args(manifest_id, target="serietestb"),
    )
    gov.verify_forecasts()
    assert gov.forecasts[second]["prev_hash"] == gov.forecasts[first]["row_hash"]
    gov.forecasts[second]["prev_hash"] = "0" * 64
    with pytest.raises(AssetError) as caught:
        gov.verify_forecasts()
    assert caught.value.code == PRECONDITION_FAILED


def test_message_records_forecast_with_server_clock():
    system, manifest_id = _system()
    incoming = build_message(
        message_type="gov.forecast.record",
        message_id=new_object_id("msg-", now=START),
        task_id="task-8101",
        sent_at="2026-11-18T10:00:00Z",
        sender="aqe",
        payload=_fields(manifest_id),
    )
    reply = system.handle(incoming)
    assert reply["payload"]["accepted"] is True
    forecast_id = reply["payload"]["object_id"]
    record = system.governance.forecasts[forecast_id]
    assert record["made_at"] == "2026-11-18T10:00:00Z"
    assert "forecast.record" in [event["action"] for event in system.governance.journal.events]
    system.governance.verify_forecasts()
