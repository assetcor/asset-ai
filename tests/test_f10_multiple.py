from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID


def _run(**inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        "unit": "1",
        **inputs,
    }
    return Engine().compute(
        method_id="f10.multiple.adjust",
        task_id="task-0041",
        inputs=payload,
    )


def test_bonferroni_caps_at_one():
    envelope = _run(p_values=["0.01", "0.80"], method="bonferroni")
    assert envelope["result"]["adjusted"] == ["0.02", "1"]
    assert envelope["result"]["m"] == "2"


def test_holm_is_monotone():
    envelope = _run(p_values=["0.01", "0.04", "0.03"], method="holm")
    assert [Decimal(item) for item in envelope["result"]["adjusted"]] == [
        Decimal("0.03"),
        Decimal("0.06"),
        Decimal("0.06"),
    ]


def test_sidak_closed_form():
    envelope = _run(p_values=["0.01", "0.01"], method="sidak")
    expected = Decimal(1) - (Decimal("0.99") ** 2)
    assert [Decimal(item) for item in envelope["result"]["adjusted"]] == [expected, expected]


def test_benjamini_hochberg():
    envelope = _run(p_values=["0.01", "0.04", "0.03"], method="benjamini_hochberg")
    assert [Decimal(item) for item in envelope["result"]["adjusted"]] == [
        Decimal("0.03"),
        Decimal("0.04"),
        Decimal("0.04"),
    ]


def test_method_is_mandatory():
    envelope = _run(p_values=["0.01", "0.02"])
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_p_value_outside_unit_interval_is_refused():
    envelope = _run(p_values=["1.2"], method="bonferroni")
    assert envelope["error"]["code"] == INPUT_INVALID
