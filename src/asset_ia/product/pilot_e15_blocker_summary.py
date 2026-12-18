"""Résumé lecture seule du blocage E-15 (fiche produit ; corpus optionnel)."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_dated_parcours_guard import dated_parcours_guard_payload
from asset_ia.product.pilot_e15_operator_snapshot import operator_e15_snapshot
from asset_ia.product.pilot_e15_status import dated_fiche_status


def e15_blocker_summary(corpus_root: Optional[Path] = None) -> dict:
    payload: dict = {
        "dated_fiche": dated_fiche_status(),
        "parcours_guard": dated_parcours_guard_payload(),
        "corpus": None,
    }
    if corpus_root is not None:
        snapshot = operator_e15_snapshot(corpus_root)
        phase = snapshot["playbook_phase"]
        payload["corpus"] = {
            "human_blockers_remaining": snapshot["corpus"]["e15_status"][
                "human_blockers_remaining"
            ],
            "playbook_phase": phase["phase"],
            "operator_hint": phase["operator_hint"],
            "next_action": snapshot["corpus"]["next_action"],
        }
    validate("pilot_e15_blocker_summary.v1.json", payload)
    return payload