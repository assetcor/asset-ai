"""Contrat du rapport AAI. Module 1, sections 3, 5 et 11.1.

Les chiffres viennent du JSON, jamais d'un modèle. I17 documente trois
populations du jeu simulé Asset Play ; ce n'est pas une égalité à forcer.
"""

from __future__ import annotations

import json
from datetime import date
from decimal import Decimal, ROUND_HALF_EVEN
from typing import List

from asset_ia.contracts import repo_root, validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.ids import require_id

KEYS = (
    "volume",
    "trades_par_sujet",
    "ecarts",
    "memes_sujets",
    "lots",
    "instantane",
    "groupes",
    "cash",
    "apres_lot",
    "duree",
    "banc_capital",
    "gains_realisables",
    "reactions",
    "risque",
    "rang",
    "signal_bitcoin",
    "medianes_collectives",
    "deplacement_hebdo",
)

LEVELS = ("etabli", "indicatif", "non_etabli")
REFERENCE_REPORT_ID = "apr-aai-20261021-v3"
I17_NOTE = (
    "I17 : 20 sujets du banc de capital simulé (analytics.validation_runs / "
    "norm_days), 19 portefeuilles de l'instantané cash, 10 sujets avec un "
    "trade de marché. Trois dénominateurs du jeu Asset Play, pas une erreur de somme."
)


def load_aai_v3() -> dict:
    path = repo_root() / "tests" / "fixtures" / "ap_report_aai_v3.json"
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def _result(report: dict, key: str) -> dict:
    for item in report["results"]:
        if item["key"] == key:
            return item
    raise AssetError(INPUT_INVALID, f"résultat absent : {key}")


def _value(report: dict, key: str) -> dict:
    payload = _result(report, key).get("value")
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, f"{key} sans valeur structurée")
    return payload


def _pct_1(numerator: int, denominator: int) -> Decimal:
    if denominator == 0:
        raise AssetError(PRECONDITION_FAILED, "dénominateur nul dans un invariant")
    ratio = (Decimal(numerator) * Decimal(1000)) / Decimal(denominator)
    return ratio.to_integral_value(rounding=ROUND_HALF_EVEN) / Decimal(10)


def invariant_failures(report: dict) -> List[str]:
    failures = []
    snap = report["snapshot"]
    proto = report["protocol"]
    volume = _value(report, "volume")
    trades = _value(report, "trades_par_sujet")
    lots = _value(report, "lots")
    follow = _value(report, "apres_lot")
    duration = _value(report, "duree")
    cash = _value(report, "cash")
    btc = _value(report, "signal_bitcoin")
    move = _value(report, "deplacement_hebdo")
    same = _value(report, "memes_sujets")
    react = _value(report, "reactions")
    bench = _value(report, "banc_capital")

    if sum(proto["window_trades"]) != snap["trades"]:
        failures.append("I1")
    if volume["buys"] + volume["sells"] != snap["trades"]:
        failures.append("I2")
    period_days = _inclusive_days(snap.get("period_start"), snap.get("period_end"))
    if period_days is not None and sum(proto["windows_days"]) != period_days:
        failures.append("I5")
    if lots["complete"] + lots["excluded"] != _result(report, "lots")["n"]:
        failures.append("I6")
    if lots["pairs_with_closed"] + lots["pairs_without_closed"] != lots["complete"]:
        failures.append("I6")
    if follow["eligible"] + follow["censored"] != lots["closed_slices"]:
        failures.append("I7")
    if duration["gain_lots"] + duration["loss_lots"] + duration["flat_lots"] != lots["closed_slices"]:
        failures.append("I8")
    counts = {level: 0 for level in LEVELS}
    for item in report["results"]:
        counts[item["level"]] += 1
    if sum(counts.values()) != 18:
        failures.append("I10")
    if report.get("report_id") == REFERENCE_REPORT_ID:
        if _pct_1(trades["max"], snap["trades"]) != Decimal("68.1"):
            failures.append("I3")
        if trades["max"] // trades["median"] != 55:
            failures.append("I4")
        if _pct_1(follow["followed"], follow["eligible"]) != Decimal("38.1"):
            failures.append("I9")
        if (counts["etabli"], counts["indicatif"], counts["non_etabli"]) != (7, 4, 7):
            failures.append("I10")
    if cash["all_cash"] + cash["mixed"] + cash["zero_cash"] != snap["portfolios"]:
        failures.append("I11")
    if btc["buys"] + btc["sells"] != _result(report, "signal_bitcoin")["n"]:
        failures.append("I12")
    if report.get("report_id") == REFERENCE_REPORT_ID:
        if _pct_1(btc["max_subject_trades"], _result(report, "signal_bitcoin")["n"]) != Decimal("57.1"):
            failures.append("I12")
        if _pct_1(_result(report, "signal_bitcoin")["n"], snap["trades"]) != Decimal("6.7"):
            failures.append("I12")
    if move["previous_trades"] + move["added"] != snap["trades"]:
        failures.append("I13")
    if same["present_03"] + same["absent_03"] != same["subjects_03"]:
        failures.append("I14")
    if same["present_04"] + same["new_04"] != same["subjects_04"]:
        failures.append("I14")
    if react["prior_buys"] + react["prior_sells"] != react["prior"]:
        failures.append("I15")
    if bench["days"] != 28:
        failures.append("I16")
    return failures


def _inclusive_days(start: object, end: object):
    if not start or not end:
        return None
    first = date.fromisoformat(str(start)[:10])
    last = date.fromisoformat(str(end)[:10])
    return (last - first).days + 1


def i17_gap(report: dict) -> dict:
    snap = report["snapshot"]
    return {
        "capital_bench_subjects": snap["capital_bench_subjects"],
        "portfolios": snap["portfolios"],
        "trading_subjects": snap["subjects"],
        "explained": True,
        "note": I17_NOTE,
    }


def validate_report(report: dict) -> None:
    validate("ap_report.v1.json", report)
    require_id(report["report_id"], "apr-")
    require_id(report["snapshot"]["snapshot_id"], "apc-")
    keys = [item["key"] for item in report["results"]]
    if tuple(keys) != KEYS:
        raise AssetError(INPUT_INVALID, "les 18 clés de résultat doivent suivre l'ordre du module 1")
    part_ids = [item["id"] for item in report["parts"]]
    if part_ids != list(range(1, 13)):
        raise AssetError(INPUT_INVALID, "les 12 parties doivent être numérotées 1..12")
    from asset_ia.akb.asset_play.backlog import items_for_result

    for item in report["results"]:
        if item["level"] == "non_etabli" and not item.get("reason"):
            raise AssetError(INPUT_INVALID, f"{item['key']} non établi sans cause")
        if item["level"] == "non_etabli" and not items_for_result(item["key"]):
            raise AssetError(
                INPUT_INVALID,
                f"CK-04 : {item['key']} non établi sans élément à collecter",
            )
        if item["n"] < report["protocol"]["publish_threshold_subjects"] and item["key"] == "medianes_collectives":
            if item["level"] != "non_etabli":
                raise AssetError(PRECONDITION_FAILED, "médiane collective sous le seuil de 30")
    failed = invariant_failures(report)
    if failed:
        raise AssetError(PRECONDITION_FAILED, "invariants de somme échoués : " + ", ".join(failed))
    gap = i17_gap(report)
    if gap["capital_bench_subjects"] == gap["portfolios"] == gap["trading_subjects"]:
        raise AssetError(
            PRECONDITION_FAILED,
            "I17 : l'écart 20/19/10 a disparu ; le documenter avant de l'effacer",
        )
