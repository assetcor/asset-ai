from decimal import Decimal

from aqe.router import plan
from asset_ia.aqe.engine import Engine
from asset_ia.errors import AMBIGUOUS_INPUT


def _inputs(**overrides):
    fields = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
    }
    fields.update(overrides)
    return fields


def test_unknown_question_is_ambiguous():
    from asset_ia.errors import AssetError
    import pytest

    with pytest.raises(AssetError) as caught:
        plan("conseil_achat", _inputs())
    assert caught.value.code == AMBIGUOUS_INPUT


def test_actualiser_selects_npv():
    route = plan(
        "actualiser",
        _inputs(cashflows=["-100", "110"], rate="0.10", timing="t0"),
    )
    assert route.spec.method_id == "f1.npv.npv"


def test_non_unique_irr_falls_back_to_mirr():
    inputs = _inputs(
        cashflows=["-100", "230", "-132"],
        timing="t0",
        finance_rate="0.10",
        reinvest_rate="0.10",
    )
    route = plan("taux_interne", inputs)
    assert route.spec.method_id == "f1.npv.mirr"
    assert route.discarded[0]["method_id"] == "f1.npv.irr"
    envelope = Engine().dispatch(question_kind="taux_interne", task_id="task-0041", inputs=inputs)
    assert "result" in envelope
    assert envelope["trace"][-1]["selected"] == "f1.npv.mirr"


def test_monte_carlo_matches_closed_form_and_reproduces():
    inputs = _inputs(seed="42", n_paths="400")
    first = Engine().compute(
        method_id="f12.simulation.mean_uniform",
        task_id="task-0041",
        inputs=inputs,
    )
    second = Engine().compute(
        method_id="f12.simulation.mean_uniform",
        task_id="task-0041",
        inputs=inputs,
    )
    assert first["result"]["value"] == second["result"]["value"]
    assert first["result"]["generator"] == "sha256_counter"
    assert first["result"]["closed_form"] == "0.5"
    error = Decimal(first["result"]["abs_error"])
    assert error < Decimal("0.05")


def test_es_is_selected_for_tail_risk():
    route = plan(
        "risque_queue",
        _inputs(
            losses=["1", "2", "3", "4"],
            coverage="0.9",
            quantile_type="7",
            missing_policy="refuse",
        ),
    )
    assert route.spec.method_id == "f19.risk.es_historical"


def test_index_expost_selects_fisher_without_guessing_formula_name():
    inputs = _inputs(
        index_timing="expost",
        p0=["1"],
        p1=["1.1"],
        q0=["10"],
        q1=["11"],
    )
    route = plan("indice_prix", inputs)
    assert route.spec.method_id == "f14.index.price"
    envelope = Engine().dispatch(question_kind="indice_prix", task_id="task-0041", inputs=inputs)
    assert envelope["result"]["formula"] == "fisher"


def test_inventory_discards_npv_without_cashflows():
    from asset_ia.errors import AssetError, PRECONDITION_FAILED
    import pytest

    with pytest.raises(AssetError) as caught:
        plan("actualiser", _inputs(rate="0.1", timing="t0"))
    assert caught.value.code == PRECONDITION_FAILED


def test_dispatch_without_kind_does_not_guess():
    from asset_ia.errors import AssetError
    import pytest

    with pytest.raises(AssetError) as caught:
        Engine().dispatch(question_kind="", task_id="task-0041", inputs=_inputs())
    assert caught.value.code == AMBIGUOUS_INPUT
