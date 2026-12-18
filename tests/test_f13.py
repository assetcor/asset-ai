"""F13.2 — élasticité-prix. Arbre d'identification ; pas d'OLS d'équilibre (F13-P01)."""

from decimal import Decimal

import pytest

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.f13.elasticity import arc
from asset_ia.aqe.pipeline import plan
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError


def _inputs(**overrides):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-18T10:00:00Z",
        "identification_design": "exogenous",
        "p0": "10",
        "p1": "12",
        "q0": "100",
        "q1": "80",
        "unit": "1",
    }
    payload.update(overrides)
    return payload


def test_arc_matches_midpoint_formula():
    p0, p1 = Decimal("10"), Decimal("12")
    q0, q1 = Decimal("100"), Decimal("80")
    expected = ((q1 - q0) / ((q0 + q1) / 2)) / ((p1 - p0) / ((p0 + p1) / 2))
    assert arc(p0, p1, q0, q1) == expected


def test_exogenous_selects_arc_not_ols():
    route = plan("elasticite_prix", _inputs())
    assert route.spec.method_id == "f13.elasticity.arc"
    assert all("ols" not in item["method_id"] for item in route.discarded)
    envelope = Engine().dispatch(
        question_kind="elasticite_prix",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["method_id"] == "f13.elasticity.arc"
    assert Decimal(envelope["result"]["value"]) < 0


def test_equilibrium_without_design_is_unidentified():
    envelope = Engine().dispatch(
        question_kind="elasticite_prix",
        task_id="task-0041",
        inputs=_inputs(identification_design="ols_equilibrium"),
    )
    assert envelope["error"]["code"] == INSUFFICIENT_DATA
    assert "non identifi" in envelope["error"]["cause"]


def test_iv_does_not_invent_2sls():
    envelope = Engine().dispatch(
        question_kind="elasticite_prix",
        task_id="task-0041",
        inputs=_inputs(identification_design="iv"),
    )
    assert envelope["error"]["code"] == PRECONDITION_FAILED
    assert "F10.6" in envelope["error"]["cause"]


def test_unknown_question_kind_is_not_guessed():
    with pytest.raises(AssetError) as caught:
        plan("elasticite_mystere", _inputs())
    assert caught.value.code == "AMBIGUOUS_INPUT"
