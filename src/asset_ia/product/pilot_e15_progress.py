"""Progression E-15 dérivée du statut (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_status import e15_status


def e15_progress_from_status(status: dict) -> dict:
    review = status["review"]
    dated = status["dated_fiche"]
    actions = human_actions_from_e15(status)
    payload = {
        "dated_fiche_import_ready": dated["import_ready"],
        "review_decisions_pending": review["in_review_count"],
        "journal_line_count": review["journal_line_count"],
        "stale_item_ids_count": len(review["stale_item_ids"]),
        "human_actions_count": len(actions["actions"]),
        "human_blockers_remaining": status["human_blockers_remaining"],
        "publishable": status["publishable"],
        "strict_preflight_ok": status["strict_preflight_ok"],
    }
    validate("pilot_e15_progress.v1.json", payload)
    return payload


def e15_progress(corpus_root: Path) -> dict:
    return e15_progress_from_status(e15_status(corpus_root))


def e15_gate_blocker_from_status(status: dict) -> dict:
    from asset_ia.product.pilot_e15_derived import e15_derived_from_status

    derived = e15_derived_from_status(status)
    payload = {
        "progress": derived["e15_progress"],
        "next_action": derived["next_action"],
    }
    validate("pilot_e15_gate_blocker.v1.json", payload)
    return payload