from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.f11.stationarity import joint_reading
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def test_quantile_type_is_mandatory():
    envelope = _run(
        "f10.describe.quantile",
        values=["1", "2", "3", "4"],
        missing_policy="refuse",
        probability="0.5",
    )
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_hyndman_fan_type7_median():
    envelope = _run(
        "f10.describe.quantile",
        values=["1", "2", "3", "4"],
        missing_policy="refuse",
        probability="0.5",
        quantile_type="7",
    )
    assert Decimal(envelope["result"]["value"]) == Decimal("2.5")
    assert envelope["result"]["quantile_type"] == "7"


def test_missing_values_are_not_filled():
    refused = _run(
        "f10.describe.quantile",
        values=["1", None, "3"],
        missing_policy="refuse",
        quantile_type="7",
    )
    assert refused["error"]["code"] == INSUFFICIENT_DATA
    dropped = _run(
        "f10.describe.quantile",
        values=["1", None, "3"],
        missing_policy="drop",
        quantile_type="7",
        probability="0.5",
    )
    assert dropped["result"]["missing"] == "1"
    assert Decimal(dropped["result"]["median"]) == Decimal("2")
    # T-09 / F10-P32 : NA distinct de zéro ; pas de comblement silencieux.


def test_zero_is_not_a_missing_value():
    envelope = _run(
        "f10.describe.quantile",
        values=["0", "2"],
        missing_policy="refuse",
        quantile_type="7",
        probability="0.5",
    )
    assert envelope["result"]["n"] == "2"


def test_ols_line():
    envelope = _run(
        "f10.regression.ols",
        y=["3", "5", "7", "9"],
        X=[["1"], ["2"], ["3"], ["4"]],
        intercept=True,
    )
    beta = [Decimal(item) for item in envelope["result"]["beta"]]
    assert abs(beta[0] - Decimal(1)) < Decimal("1e-12")
    assert abs(beta[1] - Decimal(2)) < Decimal("1e-12")
    assert "r_squared_adj" in envelope["result"]
    assert "durbin_watson" in envelope["result"]


def test_describe_returns_median_not_mean_alone():
    envelope = _run(
        "f10.describe.quantile",
        values=["1", "2", "3", "4", "100"],
        missing_policy="refuse",
        quantile_type="7",
        probability="0.5",
    )
    assert Decimal(envelope["result"]["median"]) == Decimal(3)
    assert Decimal(envelope["result"]["mean"]) != Decimal(envelope["result"]["median"])
    assert "variance" in envelope["result"]
    assert "iqr" in envelope["result"]


def test_ols_refuses_missing_y():
    envelope = _run("f10.regression.ols", y=["3", None, "7"], X=[["1"], ["2"], ["3"]])
    assert envelope["error"]["code"] == INSUFFICIENT_DATA


def test_joint_adf_kpss_matrix():
    assert joint_reading(True, False) == "stationary"
    assert joint_reading(False, True) == "unit_root"
    assert joint_reading(False, False) == "ambiguous"
    assert joint_reading(True, True) == "suspected_breaks"
    envelope = _run(
        "f11.stationarity.joint",
        adf_rejects_unit_root=False,
        kpss_rejects_stationary=False,
    )
    assert envelope["result"]["value"] == "ambiguous"


def test_pipeline_requires_vintage():
    envelope = _run("f11.series.pipeline", frequency="daily")
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_seed_is_copied_into_the_trace():
    envelope = _run("f10.reproducibility.seed", seed="42")
    assert envelope["result"]["value"] == "42"
    assert envelope["trace"][0]["seed"] == "42"


def test_precondition_n_min():
    envelope = _run(
        "f10.precondition.run",
        test_id="f10.n_min",
        values=["1"],
        n_min="5",
    )
    assert envelope["error"]["code"] == INSUFFICIENT_DATA
