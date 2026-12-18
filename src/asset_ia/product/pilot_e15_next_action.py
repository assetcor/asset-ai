"""Prochaine action humaine suggérée (lecture seule, sans exécution)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_status import e15_status

_PRIORITY = {"dated_fiche": 0, "journal_stale": 1, "review_decision": 2}


def _sort_key(row: dict) -> tuple:
    kind = row["kind"]
    tie = row.get("item_id") or row.get("canonical_key") or ""
    return (_PRIORITY.get(kind, 9), tie)


def next_human_action_from_e15(status: dict) -> dict:
    block = human_actions_from_e15(status)
    actions = block["actions"]
    chosen = min(actions, key=_sort_key) if actions else None
    if chosen is not None:
        validate(
            "pilot_e15_human_actions.v1.json",
            {"human_blockers_remaining": True, "actions": [chosen]},
        )
    payload = {
        "action": chosen,
        "remaining_count": len(actions),
        "human_blockers_remaining": block["human_blockers_remaining"],
    }
    validate("pilot_e15_next_action.v1.json", payload)
    return payload


def next_human_action(corpus_root: Path) -> dict:
    return next_human_action_from_e15(e15_status(corpus_root))