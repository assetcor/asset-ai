from asset_ia.aqe import Engine
from asset_ia.errors import PRECONDITION_FAILED
from aqe.router import route


def _inputs(**overrides):
    fields = {
        "object_id": "doc-2026-000123",
        "version": "1",
        "as_of": "2026-11-16T00:00:00Z",
        "value": "1.25",
        "unit": "1",
    }
    fields.update(overrides)
    return fields


def test_dummy_method_returns_a_valid_envelope_with_run_id():
    engine = Engine()
    envelope = engine.compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["result"]["value"] == "1.25"
    assert envelope["result"]["unit"] == "1"
    assert envelope["run_id"].startswith("run-")
    run = engine.governance.runs[envelope["run_id"]]
    assert run["status"] == "succeeded"
    assert run["task_id"] == "task-0041"
    assert "error" not in envelope


def test_failed_precondition_returns_typed_envelope():
    engine = Engine()
    envelope = engine.compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(value="-1"),
    )
    assert envelope["error"]["code"] == PRECONDITION_FAILED
    assert engine.governance.runs[envelope["run_id"]]["status"] == "failed"
    assert "result" not in envelope


def test_unknown_method_is_refused():
    from asset_ia.errors import AssetError
    import pytest

    with pytest.raises(AssetError) as caught:
        route("f01.interet_compose")
    assert caught.value.code == PRECONDITION_FAILED


def test_router_finds_the_dummy_method():
    spec = route("aqe.placeholder.identity")
    assert spec.family == "f00"
