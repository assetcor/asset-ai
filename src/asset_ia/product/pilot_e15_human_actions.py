"""Liste d'actions humaines dérivée du statut E-15 (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_status import e15_status, e15_status_from_public


def human_actions_from_e15(status: dict) -> dict:
    actions: list[dict] = []
    dated = status["dated_fiche"]
    review = status["review"]
    if not dated["import_ready"]:
        actions.append(
            {
                "kind": "dated_fiche",
                "canonical_key": dated["canonical_key"],
                "missing_fields": list(dated["missing_fields"]),
            }
        )
    for item_id in review["under_review_item_ids"]:
        actions.append({"kind": "review_decision", "item_id": item_id})
    for item_id in review["stale_item_ids"]:
        actions.append({"kind": "journal_stale", "item_id": item_id})
    payload = {
        "human_blockers_remaining": status["human_blockers_remaining"],
        "actions": actions,
    }
    validate("pilot_e15_human_actions.v1.json", payload)
    return payload


def human_actions(corpus_root: Path) -> dict:
    return human_actions_from_e15(e15_status(corpus_root))


def human_actions_from_public(public: dict) -> dict:
    return human_actions_from_e15(e15_status_from_public(public))