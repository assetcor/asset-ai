"""Protocole Guide 7.5. Les gains 0–25 % sont une hypothèse, pas une mesure."""

from __future__ import annotations

from asset_ia.clock import iso_utc
from asset_ia.contracts import load_json
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.governance.costs import summarize
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from asset_ia.values import reject_floats


def _protocol() -> dict:
    return load_json("premium_protocol_7_5.v1.json")


CRITERIA = tuple(item["id"] for item in _protocol()["criteria"])
WEIGHTS = {item["id"]: item["weight"] for item in _protocol()["criteria"]}
REPORT_TYPES = tuple(
    {"id": item["id"], "question": item["question"]} for item in _protocol()["report_types"]
)
ADVERTISED_GAIN = _protocol()["advertised_gain"]


def run_protocol(system) -> dict:
    cells = []
    now = system.clock.now()
    for item in REPORT_TYPES:
        for mode in ("standard", "premium"):
            task_id = new_object_id("task-", now=now)
            system.handle(
                build_message(
                    message_type="orchestrator.task.create",
                    message_id=new_object_id("msg-", now=now),
                    task_id=task_id,
                    sent_at=iso_utc(now),
                    sender="interface",
                    payload={
                        "mode": mode,
                        "parcours": "C",
                        "question": item["question"],
                    },
                )
            )
            costs = summarize(system.governance)
            cells.append(
                {
                    "type": item["id"],
                    "mode": mode,
                    "task_id": task_id,
                    "status": "no_model",
                    "cost_usd": costs["by_task"].get(task_id, "0"),
                }
            )
    payload = {
        "cells": cells,
        "weights": dict(WEIGHTS),
        "scores": None,
        "advertised_gain": ADVERTISED_GAIN,
        "note": "Premium et Standard : plafond 0, aucun modele (ADR-0004). Grille non notee.",
    }
    reject_floats(payload, "s104_protocol")
    return payload


def conclude(report: dict) -> dict:
    scores = report.get("scores")
    if not isinstance(scores, dict) or not scores:
        raise AssetError(
            INSUFFICIENT_DATA,
            "Guide 7.5 : ne pas conclure avant les mesures de la grille",
        )
    missing = [key for key in CRITERIA if key not in scores]
    if missing:
        raise AssetError(INSUFFICIENT_DATA, "grille incomplete")
    raise AssetError(INSUFFICIENT_DATA, "mesures Premium absentes (aucun modele)")
