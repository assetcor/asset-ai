"""Suivi des coûts gov_runs. S10.3 ; M4 4.1 ; GV-19. Plafond 0 tant que V-AR-01."""

from __future__ import annotations

from collections import defaultdict
from decimal import Decimal

from asset_ia.aqe.money import decimal
from asset_ia.clock import iso_utc
from asset_ia.contracts import load_json
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.values import reject_floats


def _caps() -> dict:
    return load_json("cost_caps_7_4.v1.json")


TASK_CAP = Decimal(_caps()["task_cap"])
PERIOD_CAP = Decimal(_caps()["period_cap"])
FALLBACK = _caps()["fallback"]["task"]
COST_KINDS = tuple(_caps()["kinds"])


def cost_of(run: dict) -> Decimal:
    value = run.get("cost_usd")
    if value in (None, ""):
        return Decimal("0")
    return decimal(value, "cost_usd")


def summarize(gov) -> dict:
    by_task = defaultdict(lambda: Decimal("0"))
    by_model = defaultdict(lambda: Decimal("0"))
    by_component = defaultdict(lambda: Decimal("0"))
    by_service = defaultdict(lambda: Decimal("0"))
    by_kind = {kind: Decimal("0") for kind in COST_KINDS}
    for run in gov.runs.values():
        amount = cost_of(run)
        by_task[run["task_id"]] += amount
        by_model[run.get("model") or "aucun"] += amount
        by_component[run["component"]] += amount
        by_service[run.get("service") or "aucun"] += amount
        kind = run.get("cost_kind") or "model"
        if kind not in by_kind:
            raise AssetError(INPUT_INVALID, f"famille de coût inconnue : {kind}")
        by_kind[kind] += amount
    overruns = []
    for task_id, total in by_task.items():
        if total > TASK_CAP:
            overruns.append(
                {
                    "task_id": task_id,
                    "total": format(total, "f"),
                    "cap": format(TASK_CAP, "f"),
                    "fallback": FALLBACK,
                }
            )
    period_total = sum(by_task.values(), Decimal("0"))
    if period_total > PERIOD_CAP:
        overruns.append(
            {
                "task_id": "*",
                "total": format(period_total, "f"),
                "cap": format(PERIOD_CAP, "f"),
                "fallback": FALLBACK,
            }
        )
    payload = {
        "by_task": {key: format(value, "f") for key, value in by_task.items()},
        "by_model": {key: format(value, "f") for key, value in by_model.items()},
        "by_component": {key: format(value, "f") for key, value in by_component.items()},
        "by_service": {key: format(value, "f") for key, value in by_service.items()},
        "by_kind": {key: format(value, "f") for key, value in by_kind.items()},
        "overruns": overruns,
        "fallback": FALLBACK,
    }
    reject_floats(payload, "cost_summary")
    return payload


def note_overrun(gov, run: dict) -> None:
    report = summarize(gov)
    task_id = run["task_id"]
    hits = [item for item in report["overruns"] if item["task_id"] in {task_id, "*"}]
    if not hits:
        return
    alert = {
        "kind": "cost_overrun",
        "task_id": task_id,
        "run_id": run["run_id"],
        "code": PRECONDITION_FAILED,
        "fallback": FALLBACK,
        "at": iso_utc(gov.clock.now()),
    }
    gov.cost_alerts.append(alert)
    gov.journal.append(
        actor="surveillance",
        action="alert.cost.overrun",
        object_id=run["run_id"],
        details={"task_id": task_id, "fallback": FALLBACK, "cap": format(TASK_CAP, "f")},
    )
    from asset_ia.ops.incidents import open_incident

    open_incident(
        gov,
        kind="cost_overrun",
        cause="plafond de coût atteint",
        effect=f"repli {FALLBACK}",
    )
