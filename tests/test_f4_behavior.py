from asset_ia.aqe.engine import Engine
from asset_ia.aqe.registry import default_registry
from asset_ia.errors import OUT_OF_DOMAIN


def test_f4_13_is_registered_and_refuses_to_invent_a_formula():
    spec = default_registry().get("f4.behavior.investors")
    assert spec.family == "f04"
    assert spec.implementation_status == "specifie"
    envelope = Engine().compute(
        method_id="f4.behavior.investors",
        task_id="task-0041",
        inputs={
            "object_id": "doc-2026-000123",
            "as_of": "2026-11-16T00:00:00Z",
            "unit": "1",
        },
    )
    assert envelope["error"]["code"] == OUT_OF_DOMAIN
    assert "F4.13" in envelope["error"]["cause"]
