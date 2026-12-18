from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.errors import AMBIGUOUS_INPUT, PRECONDITION_FAILED


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def test_es_is_primary_and_var_is_reported():
    envelope = _run(
        "f19.risk.es_historical",
        losses=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
        coverage="0.8",
        quantile_type="7",
        missing_policy="refuse",
    )
    assert "result" in envelope, envelope.get("error")
    assert envelope["result"]["primary"] == "es"
    assert Decimal(envelope["result"]["es"]) >= Decimal(envelope["result"]["var"])
    assert Decimal(envelope["result"]["value"]) == Decimal(envelope["result"]["es"])


def test_var_is_never_added():
    envelope = _run("f19.risk.add_var", var_a="1", var_b="2")
    assert envelope["error"]["code"] == PRECONDITION_FAILED
    assert envelope["error"]["alternative"] == "ES (f19.risk.es_historical)"


def test_kupiec_zero_when_exception_rate_matches_p():
    envelope = _run(
        "f19.backtest.kupiec",
        exceptions=[1, 0, 0, 0, 0],
        p="0.2",
        critical_value="3.841",
    )
    assert "result" in envelope, envelope.get("error")
    assert abs(Decimal(envelope["result"]["value"])) < Decimal("1e-12")
    assert envelope["result"]["rejects_unconditional_coverage"] is False


def test_kupiec_refuses_unsourced_critical_value():
    envelope = _run("f19.backtest.kupiec", exceptions=[0, 1], p="0.05")
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_confidence_status_is_not_a_single_number():
    envelope = _run(
        "f19.robustness.confidence",
        n="100",
        n_min="50",
        method_spread="0.02",
        max_method_spread="0.05",
    )
    assert envelope["result"]["status"] == "eleve"
    assert "sample_ok" in envelope["result"]["components"]
    assert envelope["confidence_status"]["status"] == "eleve"
