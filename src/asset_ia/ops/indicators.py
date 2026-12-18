"""Indicateurs Guide 7.6. Les chiffres viennent des dépôts ; un trou est typé."""

from __future__ import annotations

from decimal import Decimal
from pathlib import Path
from typing import Optional

from asset_ia.akb.knowledge.metrics import snapshot as knowledge_snapshot
from asset_ia.contracts import load_json, validate
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.governance.costs import summarize
from asset_ia.values import reject_floats


def collect(system, *, pilot_corpus_root: Optional[str] = None) -> dict:
    catalog = load_json("indicators_7_6.v1.json")
    gov = system.governance
    domains = [
        _traceability(gov),
        _integrity(gov),
        _search(),
        _knowledge(system, pilot_corpus_root=pilot_corpus_root),
        _forecasts(gov),
        _ops(system),
        _cost(gov),
    ]
    payload = {"domains": domains, "catalog": catalog["domains"]}
    reject_floats(payload, "indicators_7_6")
    return payload


def _share(found: int, expected: int) -> dict:
    if expected < 1:
        raise AssetError(INSUFFICIENT_DATA, "aucun cas à mesurer")
    return {
        "found": found,
        "expected": expected,
        "share": format(Decimal(found) / Decimal(expected), "f"),
    }


def _traceability(gov) -> dict:
    objects = list(gov.objects.values())
    with_prov = sum(1 for item in objects if item.get("provenance"))
    runs = list(gov.runs.values())
    recorded = sum(1 for item in runs if item.get("task_id"))
    try:
        published = _share(with_prov, len(objects))
        executions = _share(recorded, len(runs)) if runs else _insufficient("aucune exécution")
        status = "ok"
    except AssetError as error:
        if error.code != INSUFFICIENT_DATA:
            raise
        published = _insufficient(error.cause)
        executions = _insufficient(error.cause)
        status = INSUFFICIENT_DATA
    return {
        "domain": "tracabilite",
        "status": status,
        "published_with_provenance": published,
        "recorded_runs": executions,
    }


def _integrity(gov) -> dict:
    try:
        gov.journal.verify()
        chain_ok = "1"
        status = "ok"
    except AssetError:
        chain_ok = "0"
        status = PRECONDITION_FAILED
    return {"domain": "integrite", "status": status, "chain_ok": chain_ok}


def _search() -> dict:
    return {
        "domain": "recherche",
        "status": INSUFFICIENT_DATA,
        "cause": "jeu gold non fourni à collect()",
    }


def _pilot_hicp(system, *, pilot_corpus_root: Optional[str]) -> Optional[dict]:
    if pilot_corpus_root is None:
        return None
    from asset_ia.product.pilot_preflight import pilot_hicp_indicators_ok, preflight

    root = Path(pilot_corpus_root)
    if not root.is_dir():
        payload = {
            "status": INSUFFICIENT_DATA,
            "cause": "corpus pilote illisible",
        }
        validate("pilot_hicp_indicators.v1.json", payload)
        return payload
    try:
        block = preflight(root)
    except AssetError as error:
        payload = {"status": error.code, "cause": error.cause}
        validate("pilot_hicp_indicators.v1.json", payload)
        return payload
    return pilot_hicp_indicators_ok(block)


def _knowledge(system, *, pilot_corpus_root: Optional[str] = None) -> dict:
    pilot = _pilot_hicp(system, pilot_corpus_root=pilot_corpus_root)
    knowledge = getattr(system, "knowledge", None)
    if knowledge is None:
        payload = {
            "domain": "connaissance",
            "status": INSUFFICIENT_DATA,
            "cause": "Core Knowledge non attaché",
        }
        if pilot is not None:
            payload["pilot_hicp"] = pilot
        return payload
    try:
        snap = knowledge_snapshot(knowledge)
    except AssetError as error:
        if error.code != INSUFFICIENT_DATA:
            raise
        payload = {"domain": "connaissance", "status": INSUFFICIENT_DATA, "cause": error.cause}
        if pilot is not None:
            payload["pilot_hicp"] = pilot
        return payload
    validated = [
        item for item in knowledge.items.values() if item.get("status") == "validated"
    ]
    two_sources = 0
    for item in validated:
        keys = {row["target_id"] for row in knowledge.evidence.values() if row.get("item_id") == item.get("item_id") or row.get("canonical_key") == item.get("canonical_key")}
        if len(keys) >= 2:
            two_sources += 1
    payload = {
        "domain": "connaissance",
        "status": "ok",
        "snapshot": snap,
        "validated_with_two_sources": {
            "found": two_sources,
            "expected": len(validated),
        },
        "review_backlog": snap["review_backlog"],
    }
    if pilot is not None:
        payload["pilot_hicp"] = pilot
    return payload


def _forecasts(gov) -> dict:
    if not gov.forecasts:
        return {
            "domain": "prevision",
            "status": INSUFFICIENT_DATA,
            "cause": "aucune prévision",
        }
    due_eval = 0
    evaluated = 0
    for forecast_id, forecast in gov.forecasts.items():
        outcome = gov.outcomes.get(forecast_id)
        if outcome and outcome.get("evaluation") is not None:
            evaluated += 1
            if outcome.get("observed_at") and forecast.get("due_at"):
                if outcome["observed_at"] >= forecast["due_at"]:
                    due_eval += 1
    return {
        "domain": "prevision",
        "status": "ok",
        "coverage": {"found": evaluated, "expected": len(gov.forecasts)},
        "on_time": {"found": due_eval, "expected": evaluated if evaluated else len(gov.forecasts)},
        "skill_vs_baseline": _insufficient("apport non mesuré (point isolé, F19.4)"),
    }


def _ops(system) -> dict:
    missing = list(system.watch.missing())
    return {
        "domain": "exploitation",
        "status": "ok",
        "missing_heartbeats": missing,
        "missing_count": len(missing),
        "index_lag": _insufficient("retard d'index non mesuré (pas d'index hébergé)"),
        "occupancy": _insufficient("occupation de base non mesurée (V-GV-03, pas de db-push)"),
    }


def _cost(gov) -> dict:
    return {"domain": "cout", "status": "ok", "summary": summarize(gov)}


def _insufficient(cause: str) -> dict:
    return {"status": INSUFFICIENT_DATA, "cause": cause}
