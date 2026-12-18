"""Surfaces E-15 dérivées d'un bloc e15_status (lecture seule)."""

from __future__ import annotations

from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_progress import e15_progress_from_status


def e15_derived_from_status(status: dict) -> dict:
    """human_actions, e15_progress et next_action — même dérivation partout."""
    return {
        "human_actions": human_actions_from_e15(status),
        "e15_progress": e15_progress_from_status(status),
        "next_action": next_human_action_from_e15(status),
    }


def e15_surfaces_from_public(public: dict) -> dict:
    from asset_ia.product.pilot_e15_status import e15_status_from_public

    e15 = e15_status_from_public(public)
    return {"e15_status": e15, **e15_derived_from_status(e15)}