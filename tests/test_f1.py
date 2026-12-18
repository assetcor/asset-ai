from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.f1 import npv as npv_mod
from asset_ia.aqe.f1.solvers import brent, newton
from asset_ia.errors import AMBIGUOUS_INPUT, OUT_OF_DOMAIN, PRECONDITION_FAILED


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def _value(method_id, **inputs) -> Decimal:
    envelope = _run(method_id, **inputs)
    assert "result" in envelope, envelope.get("error")
    return Decimal(envelope["result"]["value"])


def test_npv_zero_when_rate_matches_payoff():
    # Manuel : -100 en t=0, +110 en t=1, r=10 % → VAN nulle (F1-P04, convention t=0).
    value = _value("f1.npv.npv", cashflows=["-100", "110"], rate="0.10", timing="t0", unit="EUR")
    assert abs(value) < Decimal("1e-12")


def test_npv_excel_style_discounts_the_first_flow():
    t0 = _value("f1.npv.npv", cashflows=["-100", "110"], rate="0.10", timing="t0")
    t1 = _value("f1.npv.npv", cashflows=["-100", "110"], rate="0.10", timing="t1")
    assert t1 == t0 / Decimal("1.10")


def test_npv_refuses_missing_timing():
    envelope = _run("f1.npv.npv", cashflows=["-100", "110"], rate="0.10")
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_irr_on_a_single_sign_change():
    value = _value("f1.npv.irr", cashflows=["-100", "110"], timing="t0")
    assert abs(value - Decimal("0.10")) < Decimal("1e-10")


def test_irr_rejects_two_sign_changes():
    envelope = _run("f1.npv.irr", cashflows=["-100", "230", "-132"], timing="t0")
    assert envelope["error"]["code"] == PRECONDITION_FAILED
    assert envelope["error"]["alternative"] == "VAN ou MIRR"


def test_gordon_rejects_g_ge_r():
    envelope = _run("f1.rentes.gordon", next_dividend="2.5", rate="0.08", growth="0.08")
    assert envelope["error"]["code"] == OUT_OF_DOMAIN


def test_gordon_manual_case():
    value = _value("f1.rentes.gordon", next_dividend="2.5", rate="0.08", growth="0.03")
    assert value == Decimal("50")


def test_leap_year_act365f():
    value = _value(
        "f1.conventions.day_count",
        start="2024-02-28",
        end="2024-03-01",
        day_basis="act_365f",
    )
    assert value == Decimal(2) / Decimal(365)


def test_xnpv_requires_day_basis():
    envelope = _run(
        "f1.npv.xnpv",
        cashflows=[
            {"date": "2020-01-01", "amount": "-1000"},
            {"date": "2021-01-01", "amount": "1100"},
        ],
        rate="0.10",
    )
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_xirr_act365f_one_year():
    value = _value(
        "f1.npv.xirr",
        cashflows=[
            {"date": "2021-01-01", "amount": "-100"},
            {"date": "2022-01-01", "amount": "110"},
        ],
        day_basis="act_365f",
    )
    assert abs(value - Decimal("0.10")) < Decimal("1e-9")


def test_fisher_is_exact():
    value = _value("f1.returns.fisher", nominal="0.10", inflation="0.02")
    expected = (Decimal("1.10") / Decimal("1.02")) - 1
    assert value == expected


def test_fx_keeps_cross_term():
    value = _value("f1.returns.fx", local="0.10", fx="0.05")
    assert value == (Decimal("1.10") * Decimal("1.05")) - 1


def test_annualization_table_actions_vs_crypto():
    equity = _value("f1.conventions.annualisation", asset_class="actions")
    crypto = _value("f1.conventions.annualisation", asset_class="crypto")
    assert equity == Decimal(252)
    assert crypto == Decimal(365)


def test_annualization_ambiguous_without_class():
    envelope = _run("f1.returns.annualize", rate="0.01", convention="compound")
    assert envelope["error"]["code"] == AMBIGUOUS_INPUT


def test_curve_log_linear_and_no_extrapolation():
    knots = [{"t": "0", "df": "1"}, {"t": "1", "df": "0.9"}]
    mid = _value("f1.curve.log_linear_df", knots=knots, t="0.5")
    expected = (Decimal("0.9").ln() / 2).exp()
    assert abs(mid - expected) < Decimal("1e-12")
    envelope = _run("f1.curve.log_linear_df", knots=knots, t="2")
    assert envelope["error"]["code"] == OUT_OF_DOMAIN


def test_solvers_agree_on_a_quadratic(monkeypatch=None):
    def fn(x: Decimal) -> Decimal:
        return x * x - Decimal(4)

    def der(x: Decimal) -> Decimal:
        return 2 * x

    root_b = brent(fn, Decimal("0"), Decimal("3"))
    root_n = newton(fn, der, Decimal("1"))
    assert abs(root_b - Decimal(2)) < Decimal("1e-10")
    assert abs(root_n - Decimal(2)) < Decimal("1e-10")


def test_npv_homogeneous():
    one = npv_mod.npv([Decimal("-100"), Decimal("110")], Decimal("0.1"), "t0")
    two = npv_mod.npv([Decimal("-200"), Decimal("220")], Decimal("0.1"), "t0")
    assert two == one * 2


def test_modified_following_stays_in_month():
    envelope = _run(
        "f1.conventions.business_day",
        date="2026-11-29",
        convention="modified_following",
        calendar="weekends_only",
    )
    # 29 nov 2026 is Sunday; following would be 30 Nov (Monday) still November.
    assert envelope["result"]["value"] == "2026-11-30"
