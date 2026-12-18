from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.errors import PRECONDITION_FAILED


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def test_solver_tree_refuses_unwired_lp():
    envelope = _run("f20.classify.solver", problem_class="lp", linear=True, integer=False)
    assert envelope["result"]["value"] == "lp_unwired"
    assert envelope["result"]["wired"] is False


def test_certified_root_is_verified_outside_solver():
    envelope = _run(
        "f20.root.certified",
        coefficients=["-2", "1"],
        left="0",
        right="5",
        solver="brent",
        tol="1e-12",
    )
    assert "result" in envelope, envelope.get("error")
    assert abs(Decimal(envelope["result"]["value"]) - Decimal(2)) < Decimal("1e-10")
    assert envelope["result"]["certificate"]["verified_outside_solver"] is True
    assert envelope["result"]["status"] == "optimal"


def test_infeasible_interval_returns_conflicting_bounds():
    envelope = _run(
        "f20.root.certified",
        coefficients=["1", "0", "1"],
        left="-1",
        right="1",
        solver="brent",
        tol="1e-12",
    )
    assert envelope["error"]["code"] == PRECONDITION_FAILED
    assert "contraintes en conflit" in envelope["error"]["cause"]


def test_bound_iis():
    envelope = _run("f20.diagnose.bounds", lower="2", upper="1")
    assert envelope["result"]["status"] == "infeasible"
    assert envelope["result"]["iis"] == ["lower", "upper"]
