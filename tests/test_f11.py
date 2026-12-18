from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.f11.stationarity import joint_reading
from asset_ia.errors import AMBIGUOUS_INPUT


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def test_joint_matrix_covers_four_cells():
    assert joint_reading(True, False) == "stationary"
    assert joint_reading(False, True) == "unit_root"
    assert joint_reading(False, False) == "ambiguous"
    assert joint_reading(True, True) == "suspected_breaks"


def test_adf_refuses_unsourced_critical_value():
    envelope = _run(
        "f11.stationarity.adf",
        values=["1", "2", "1.5", "2.2", "1.8"],
        specification="const",
        lags="0",
    )
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_adf_on_oscillating_series_rejects_unit_root_against_sourced_threshold():
    values = ["1", "2", "1.5", "2.2", "1.8", "2.1", "1.9", "2.0", "1.7", "1.95"]
    reject = _run(
        "f11.stationarity.adf",
        values=values,
        specification="const",
        lags="0",
        critical_value="10",
    )
    keep = _run(
        "f11.stationarity.adf",
        values=values,
        specification="const",
        lags="0",
        critical_value="-100",
    )
    assert "result" in reject, reject.get("error")
    assert reject["result"]["rejects_unit_root"] is True
    assert keep["result"]["rejects_unit_root"] is False
    assert Decimal(reject["result"]["value"]) == Decimal(keep["result"]["value"])


def test_kpss_on_constant_series_does_not_reject_level_stationarity():
    envelope = _run(
        "f11.stationarity.kpss",
        values=["5", "5", "5", "5", "5", "5"],
        specification="level",
        lags="0",
        critical_value="0.463",
    )
    assert "result" in envelope, envelope.get("error")
    assert Decimal(envelope["result"]["value"]) == Decimal(0)
    assert envelope["result"]["rejects_stationary"] is False


def test_pipeline_requires_vintage_and_frequency():
    missing_vintage = _run("f11.series.pipeline", frequency="daily")
    assert missing_vintage["error"]["code"] == AMBIGUOUS_INPUT
    missing_freq = _run("f11.series.pipeline", vintage="2026-11-16")
    assert missing_freq["error"]["code"] == AMBIGUOUS_INPUT


def test_ljung_box_refuses_unsourced_chi_square():
    envelope = _run(
        "f11.series.ljung_box",
        values=["1", "0", "-1", "0", "1", "0", "-1"],
        lags="2",
    )
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_pipeline_joint_from_flags_and_keeps_discarded():
    envelope = _run(
        "f11.series.pipeline",
        vintage="2026-11-16",
        frequency="daily",
        adf_rejects_unit_root=False,
        kpss_rejects_stationary=False,
    )
    assert envelope["result"]["value"] == "ambiguous"
    assert envelope["result"]["steps"]["4_integration"] == "ambiguous"
    assert envelope["result"]["steps"]["7_class"] == "inconclusive"
    assert envelope["result"]["discarded"][0]["method_id"] == "arima_on_levels"
