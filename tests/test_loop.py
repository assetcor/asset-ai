from datetime import datetime, timezone

import pytest

from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message


START = datetime(2026, 11, 16, 12, 0, tzinfo=timezone.utc)


def _message(system, message_type, payload, task_id=None, sender="interface"):
    return build_message(
        message_type=message_type,
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id=task_id or new_object_id("task-", now=system.clock.now()),
        sent_at="2026-11-16T12:00:00Z",
        sender=sender,
        payload=payload,
    )


def test_task_to_envelope_without_external_api():
    system = AssetIA(Clock(START))
    incoming = _message(
        system,
        "orchestrator.task.create",
        {
            "mode": "standard",
            "compute": {
                "method_id": "f1.npv.npv",
                "inputs": {
                    "object_id": "doc-2026-000123",
                    "as_of": "2026-11-16T00:00:00Z",
                    "cashflows": ["-100", "110"],
                    "rate": "0.10",
                    "timing": "t0",
                    "unit": "EUR",
                },
            },
        },
    )
    reply = system.handle(incoming)
    envelope = reply["payload"]["envelope"]
    from decimal import Decimal

    assert abs(Decimal(envelope["result"]["value"])) < Decimal("1e-12")
    assert envelope["run_id"] in system.governance.runs
    assert system.governance.runs[envelope["run_id"]]["status"] == "succeeded"
    assert reply["message_type"] == "orchestrator.task.status"


def test_source_data_refuses_remote_fetch():
    system = AssetIA(Clock(START))
    incoming = _message(
        system,
        "sourcedata.dataset.request",
        {
            "source_id": "fixture_macro",
            "series_ref": "BTC",
            "unit": "USD",
            "as_of": "2026-11-16T00:00:00Z",
        },
        sender="source_data",
    )
    with pytest.raises(AssetError) as caught:
        system.handle(incoming)
    assert caught.value.code == PRECONDITION_FAILED


def test_question_kind_is_routed_without_method_id():
    system = AssetIA(Clock(START))
    incoming = _message(
        system,
        "aqe.compute.request",
        {
            "question_kind": "actualiser",
            "inputs": {
                "object_id": "doc-2026-000123",
                "as_of": "2026-11-16T00:00:00Z",
                "cashflows": ["-100", "110"],
                "rate": "0.10",
                "timing": "t0",
                "unit": "EUR",
            },
        },
    )
    reply = system.handle(incoming)
    envelope = reply["payload"]["envelope"]
    assert envelope["method_id"] == "f1.npv.npv"
    assert "result" in envelope


def test_compute_request_is_journalized():
    system = AssetIA(Clock(START))
    incoming = _message(
        system,
        "aqe.compute.request",
        {
            "method_id": "aqe.placeholder.identity",
            "inputs": {
                "object_id": "doc-2026-000123",
                "as_of": "2026-11-16T00:00:00Z",
                "value": "2",
                "unit": "1",
            },
        },
    )
    reply = system.handle(incoming)
    assert reply["message_type"] == "aqe.compute.result"
    assert reply["payload"]["envelope"]["result"]["value"] == "2"
