"""Parcours E — Bitcoin 24 h. ADR-0017. Pas d'HTTP. Pas de cours de marché."""

from __future__ import annotations

from datetime import date, timedelta
from typing import Optional

from asset_ia.aqe.money import decimal
from asset_ia.clock import iso_utc
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.governance.evaluate import evaluate_forecast

TARGET = "btcusd"
VARIABLE = "rendement logarithmique sur 24 h"
HORIZON_HOURS = 24
ANCHOR_HOUR_UTC = 10
SERIES_REF = "BTCUSD.TEST"
SOURCE_ID = "fixture_btc24h"
PRICE_UNIT = "USD"
RETURN_UNIT = "1"
QUANTILE_TYPE = "7"
QUANTILE_PS = ("0.1", "0.5", "0.9")
SEED = 20261118
LESSON_KEY = "ck.forecast.btc24h_fixture_limit"
# Échelle synthétique (graine 20261118). Dernier élément = prix d'échéance de test.
SYNTHETIC_PRICES = ("100", "102", "101", "103", "99", "100", "104", "101", "99")


def synthetic_prices(*, seed: int = SEED) -> list:
    if seed != SEED:
        raise AssetError(PRECONDITION_FAILED, "seule la graine de fixture documentée est admise")
    return list(SYNTHETIC_PRICES)


def run_case(system, *, task_id: str, end_price: Optional[str]) -> dict:
    """Boucle sur un jeu de test local. Les prix ne sont pas un cours Bitcoin."""
    gov = system.governance
    if not gov.allow_test_sources:
        raise AssetError(
            PRECONDITION_FAILED,
            "source de test refusée hors environnement de test",
        )
    t0 = gov.clock.now()
    if t0.hour != ANCHOR_HOUR_UTC or t0.minute != 0 or t0.second != 0:
        raise AssetError(
            PRECONDITION_FAILED,
            "instantané quotidien exigé à 10:00:00Z (marché 24 h : pas de clôture)",
        )
    _ensure_source(gov)
    prices = synthetic_prices()
    history = prices[:-1]
    start_price = history[-1]
    history_snap = _ingest(
        system,
        observations=_history_rows(t0.date(), history),
        as_of=iso_utc(t0),
    )
    returns = _history_log_returns(system, task_id=task_id, prices=history, as_of=iso_utc(t0))
    quantiles = {
        p: _quantile(system, task_id=task_id, values=returns, probability=p, as_of=iso_utc(t0))
        for p in QUANTILE_PS
    }
    p_up = _share_positive(system, task_id=task_id, values=returns, as_of=iso_utc(t0))
    implied = _implied_price(
        system,
        task_id=task_id,
        start=start_price,
        log_return=quantiles["0.5"],
        as_of=iso_utc(t0),
    )
    signal = _signal(quantiles["0.5"])
    manifest_id = gov.create_manifest(
        actor="orchestrator",
        task_id=task_id,
        as_of=t0,
        items=[{"id": history_snap["snapshot_id"], "version": "1", "module": "source_data"}],
        models=[{"name": "historical_interval", "role": "baseline"}],
        methods=[
            {"method_id": "f1.returns.log", "version": "0.1"},
            {"method_id": "f10.describe.quantile", "version": "0.1"},
        ],
    )
    forecast_id = gov.record_forecast(
        actor="aqe",
        target=TARGET,
        variable_definition=VARIABLE,
        horizon_hours=HORIZON_HOURS,
        due_at=t0 + timedelta(hours=HORIZON_HOURS),
        prediction_kind="intervalle",
        prediction={
            "low": quantiles["0.1"],
            "median": quantiles["0.5"],
            "high": quantiles["0.9"],
            "unit": RETURN_UNIT,
            "quantile_type": QUANTILE_TYPE,
        },
        baseline={
            "kind": "naive",
            "value": "0",
            "unit": RETURN_UNIT,
            "low": quantiles["0.1"],
            "high": quantiles["0.9"],
        },
        method_refs=[
            {"method_id": "f1.returns.log", "version": "0.1"},
            {"method_id": "f10.describe.quantile", "version": "0.1"},
        ],
        inputs_manifest_id=manifest_id,
        model_info={"name": "historical_interval", "version": "0.1"},
        limits=(
            "Jeu de test local ; pas un cours de marché ; pas l'intervalle fictif ±0,03 ; "
            "indice agrégé réel non branché (ADR-0017)."
        ),
        created_by="aqe",
    )
    gov.clock.advance(timedelta(hours=HORIZON_HOURS))
    t1 = gov.clock.now()
    if end_price is None:
        raise AssetError(
            INSUFFICIENT_DATA,
            "prix manquant à l'échéance : prévision non évaluable, pas de comblement",
        )
    end_snap = _ingest(
        system,
        observations=[{"period": t1.date().isoformat(), "value": end_price}],
        as_of=iso_utc(t1),
    )
    realized = _require(
        system.engine.compute(
            method_id="f1.returns.log",
            task_id=task_id,
            inputs={
                "object_id": end_snap["snapshot_id"],
                "as_of": iso_utc(t1),
                "start": start_price,
                "end": end_price,
            },
        )
    )
    gov.record_outcome(
        actor="source_data",
        forecast_id=forecast_id,
        observed_at=t1,
        observed={"value": str(realized), "unit": RETURN_UNIT},
        data_source={
            "source": SOURCE_ID,
            "as_of": iso_utc(t1),
            "snapshot_id": end_snap["snapshot_id"],
        },
    )
    evaluation = evaluate_forecast(system.engine, forecast_id, task_id=task_id)
    return {
        "forecast_id": forecast_id,
        "start_snapshot_id": history_snap["snapshot_id"],
        "end_snapshot_id": end_snap["snapshot_id"],
        "realized": str(realized),
        "quantiles": quantiles,
        "derived": {"p_up": p_up, "signal": signal, "implied_price": implied},
        "evaluation": evaluation,
    }


def aggregate_evaluations(gov) -> dict:
    """Pas de conclusion de couverture sans plusieurs évaluations comparables (GV-42)."""
    done = [
        forecast_id
        for forecast_id, forecast in gov.forecasts.items()
        if forecast.get("target") == TARGET and forecast_id in gov.outcomes
    ]
    if len(done) < 2:
        raise AssetError(
            INSUFFICIENT_DATA,
            "pas de conclusion : effectif d'évaluations insuffisant",
        )
    return {"n": str(len(done)), "target": TARGET}


def run_parcours_e(system, *, task_id: str, end_price: Optional[str]) -> dict:
    beat = system.watch.beat(
        "btc24h_loop",
        items_processed=1,
        note="ancre 10:00:00Z ; fixture locale, pas un cours Bitcoin",
    )
    result = run_case(system, task_id=task_id, end_price=end_price)
    try:
        aggregate = aggregate_evaluations(system.governance)
    except AssetError as error:
        aggregate = {"error": error.to_object()}
    if system.knowledge is not None and LESSON_KEY not in system.knowledge.items:
        system.knowledge.create_item(
            actor="investigation",
            canonical_key=LESSON_KEY,
            item_type="limite",
            nature="connaissance_reutilisable",
            title_fr="La fixture Bitcoin 24 h n'est pas un cours de marché",
            title_en="The Bitcoin 24h fixture is not a market price",
            statement=(
                "L'intervalle de test ADR-0017 ne mesure pas un Bitcoin réel. "
                "Ce n'est pas un fait de marché."
            ),
            limits="Jeu de test ; V-GV-09 ouvert.",
        )
    result["heartbeat"] = beat
    result["aggregate"] = aggregate
    result["lesson_key"] = LESSON_KEY
    return result


def refuse_remote_fetch() -> None:
    raise AssetError(
        PRECONDITION_FAILED,
        "V-GV-09 : récupération HTTP Bitcoin non branchée ; instantané local obligatoire",
    )


def _ensure_source(gov) -> None:
    if SOURCE_ID in gov.sources:
        return
    gov.register_source(
        actor="orchestrator",
        source_id=SOURCE_ID,
        name="Fixture Bitcoin 24 h",
        provider_kind="donnees",
        tier=3,
        access_method="manuel",
        auth_required=False,
        key_ref=None,
        rate_limit_note="jeu de test local ; pas d'HTTP ; pas un cours Bitcoin",
        license_class="interne",
        terms_checked_on=date(2026, 11, 18),
        is_test=True,
    )


def _ingest(system, *, observations: list, as_of: str) -> dict:
    return system.source_data.ingest(
        actor="source_data",
        source_id=SOURCE_ID,
        series_ref=SERIES_REF,
        unit=PRICE_UNIT,
        as_of=as_of,
        observations=observations,
        quality={"gaps": [], "breaks": [], "treatments": []},
    )


def _history_rows(end_day, prices: list) -> list:
    start_day = end_day - timedelta(days=len(prices) - 1)
    rows = []
    for index, price in enumerate(prices):
        rows.append({"period": (start_day + timedelta(days=index)).isoformat(), "value": price})
    return rows


def _history_log_returns(system, *, task_id: str, prices: list, as_of: str) -> list:
    values = []
    object_id = "doc-2026-000123"
    for start, end in zip(prices, prices[1:]):
        values.append(
            str(
                _require(
                    system.engine.compute(
                        method_id="f1.returns.log",
                        task_id=task_id,
                        inputs={
                            "object_id": object_id,
                            "as_of": as_of,
                            "start": start,
                            "end": end,
                        },
                    )
                )
            )
        )
    return values


def _quantile(system, *, task_id: str, values: list, probability: str, as_of: str) -> str:
    return str(
        _require(
            system.engine.compute(
                method_id="f10.describe.quantile",
                task_id=task_id,
                inputs={
                    "object_id": "doc-2026-000123",
                    "as_of": as_of,
                    "values": values,
                    "missing_policy": "refuse",
                    "quantile_type": QUANTILE_TYPE,
                    "probability": probability,
                    "unit": RETURN_UNIT,
                },
            )
        )
    )


def _share_positive(system, *, task_id: str, values: list, as_of: str) -> str:
    return str(
        _require(
            system.engine.compute(
                method_id="f10.describe.share_positive",
                task_id=task_id,
                inputs={
                    "object_id": "doc-2026-000123",
                    "as_of": as_of,
                    "values": values,
                    "missing_policy": "refuse",
                },
            )
        )
    )


def _implied_price(system, *, task_id: str, start: str, log_return: str, as_of: str) -> str:
    return str(
        _require(
            system.engine.compute(
                method_id="f1.returns.end_from_log",
                task_id=task_id,
                inputs={
                    "object_id": "doc-2026-000123",
                    "as_of": as_of,
                    "start": start,
                    "log_return": log_return,
                    "unit": PRICE_UNIT,
                },
            )
        )
    )


def _signal(median: str) -> str:
    value = decimal(median, "median")
    if value > 0:
        return "hausse"
    if value < 0:
        return "baisse"
    return "inchange"


def _require(envelope: dict):
    if "error" in envelope:
        error = envelope["error"]
        raise AssetError(error["code"], error.get("cause") or "calcul AQE en échec")
    return envelope["result"]["value"]
