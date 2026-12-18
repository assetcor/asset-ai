from decimal import Decimal

from asset_ia.aqe.engine import Engine
from asset_ia.errors import AMBIGUOUS_INPUT, OUT_OF_DOMAIN


def _run(method_id, **inputs):
    payload = {
        "object_id": "doc-2026-000123",
        "as_of": "2026-11-16T00:00:00Z",
        **inputs,
    }
    return Engine().compute(method_id=method_id, task_id="task-0041", inputs=payload)


def test_capm_manual():
    envelope = _run(
        "f9.capm.expected_return",
        risk_free="0.03",
        beta="1.2",
        equity_risk_premium="0.05",
    )
    assert Decimal(envelope["result"]["value"]) == Decimal("0.09")
    assert envelope["robustness"]["local"]["beta"] == "0.05"


def test_sharpe_manual_and_refuses_missing_annualization():
    envelope = _run(
        "f9.performance.sharpe",
        portfolio_return="0.12",
        risk_free="0.02",
        sigma="0.20",
        already_annualized=True,
    )
    assert Decimal(envelope["result"]["value"]) == Decimal("0.5")
    missing = _run(
        "f9.performance.sharpe",
        portfolio_return="0.12",
        risk_free="0.02",
        sigma="0.20",
    )
    assert missing["error"]["code"] == AMBIGUOUS_INPUT


def test_par_bond_price_and_macaulay():
    price = _run(
        "f5.bond.price",
        face="100",
        coupon_rate="0.05",
        ytm="0.05",
        maturity="2",
        coupon_frequency="annual",
        unit="1",
    )
    assert abs(Decimal(price["result"]["value"]) - Decimal(100)) < Decimal("1e-12")
    duration = _run(
        "f5.duration.macaulay",
        face="100",
        coupon_rate="0.05",
        ytm="0.05",
        maturity="2",
        coupon_frequency="annual",
    )
    mac = Decimal(duration["result"]["value"])
    expected = (Decimal(1) * Decimal("5") / Decimal("1.05") + Decimal(2) * Decimal("105") / Decimal("1.05") ** 2) / Decimal(100)
    assert abs(mac - expected) < Decimal("1e-12")


def test_dcf_gordon_terminal_and_g_ge_r():
    envelope = _run(
        "f3.dcf.fcff",
        cashflows=["10", "10", "10"],
        rate="0.10",
        growth="0.02",
        timing="t1",
        terminal="gordon",
        tv_share_alert="0.90",
        unit="1",
    )
    assert "result" in envelope, envelope.get("error")
    tv = Decimal("127.5")
    ev = Decimal("10") / Decimal("1.1") + Decimal("10") / Decimal("1.21") + (Decimal("10") + tv) / Decimal("1.331")
    assert abs(Decimal(envelope["result"]["value"]) - ev) < Decimal("1e-10")
    failed = _run(
        "f3.dcf.fcff",
        cashflows=["10"],
        rate="0.05",
        growth="0.05",
        timing="t1",
        terminal="gordon",
    )
    assert failed["error"]["code"] == OUT_OF_DOMAIN


def test_ebitda_and_roe_and_dupont():
    ebitda = _run(
        "f2.aggregates.compute",
        aggregate="ebitda",
        operating_profit="20",
        depreciation_amortization="5",
        unit="1",
    )
    assert Decimal(ebitda["result"]["value"]) == Decimal(25)
    roe = _run("f2.ratios.compute", ratio="roe", net_income="10", equity="50")
    assert Decimal(roe["result"]["value"]) == Decimal("0.2")
    zero = _run("f2.ratios.compute", ratio="roe", net_income="10", equity="0")
    assert zero["error"]["code"] == OUT_OF_DOMAIN
    dupont = _run(
        "f2.ratios.dupont",
        net_income="10",
        sales="100",
        assets="200",
        equity="50",
    )
    assert Decimal(dupont["result"]["value"]) == Decimal("0.2")


def test_fcff_refuses_missing_nwc_change():
    envelope = _run(
        "f2.aggregates.compute",
        aggregate="fcff",
        nopat="10",
        depreciation_amortization="2",
        capex="3",
    )
    assert envelope["error"]["code"] == "INPUT_INVALID"


def test_laspeyres_paasche_fisher():
    laspeyres = _run(
        "f14.index.price",
        formula="laspeyres",
        p0=["1", "2"],
        p1=["1.1", "2.2"],
        q0=["10", "5"],
    )
    assert Decimal(laspeyres["result"]["value"]) == Decimal("1.1")
    fisher = _run(
        "f14.index.price",
        formula="fisher",
        p0=["1", "2"],
        p1=["1.1", "2.2"],
        q0=["10", "5"],
        q1=["12", "4"],
    )
    pl = Decimal("1.1")
    pp = (Decimal("1.1") * Decimal("12") + Decimal("2.2") * Decimal("4")) / (Decimal("1") * Decimal("12") + Decimal("2") * Decimal("4"))
    assert abs(Decimal(fisher["result"]["value"]) - (pl * pp).sqrt()) < Decimal("1e-12")
