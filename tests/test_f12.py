from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.f12.montecarlo import CLOSED_VARIANCE, paths_for_precision


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def test_crude_mc_matches_closed_form_and_reproduces():
    inputs = dict(seed="42", n_paths="400", variance_reduction="none")
    first = _run("f12.simulation.mean_uniform", **inputs)
    second = _run("f12.simulation.mean_uniform", **inputs)
    assert first["result"]["value"] == second["result"]["value"]
    assert first["result"]["generator"] == "sha256_counter"
    assert first["result"]["closed_form"] == "0.5"
    assert Decimal(first["result"]["abs_error"]) < Decimal("0.05")


def test_antithetic_pairs_reproduce_one_half_exactly():
    envelope = _run(
        "f12.simulation.mean_uniform",
        seed="7",
        n_paths="20",
        variance_reduction="antithetic",
    )
    assert Decimal(envelope["result"]["value"]) == Decimal("0.5")
    assert envelope["result"]["variance_reduction"] == "antithetic"
    assert Decimal(envelope["result"]["standard_error"]) == Decimal(0)


def test_n_paths_from_target_precision():
    z = Decimal(2)
    target = Decimal("0.1")
    expected = paths_for_precision(z, CLOSED_VARIANCE.sqrt(), target)
    envelope = _run(
        "f12.simulation.mean_uniform",
        seed="1",
        z="2",
        target_se="0.1",
        variance_reduction="none",
    )
    assert envelope["result"]["n_paths_source"] == "n=(z*sigma/eps)^2"
    assert int(envelope["result"]["n_draws"]) == expected


def test_closed_form_validation_uses_supplied_tolerance():
    envelope = _run(
        "f12.validation.closed_form",
        seed="42",
        n_paths="400",
        variance_reduction="none",
        max_abs_error="0.05",
    )
    assert envelope["result"]["validation"] == "passed"
