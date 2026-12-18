"""Vue opérateur : fiche datée produit + surfaces E-15 corpus (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase_from_snapshot
from asset_ia.product.pilot_e15_progress import e15_gate_blocker_from_status
from asset_ia.product.pilot_e15_status import dated_fiche_status
from asset_ia.product.pilot_hicp_checks_bundle import build_pilot_hicp_checks_bundle


def operator_e15_snapshot(corpus_root: Path) -> dict:
    bundle = build_pilot_hicp_checks_bundle(corpus_root)
    e15 = bundle["e15_status"]
    payload = {
        "dated_fiche_product": dated_fiche_status(),
        "corpus": {
            "e15_status": e15,
            "human_actions": bundle["human_actions"],
            "e15_progress": bundle["e15_progress"],
            "next_action": bundle["next_action"],
            "gate_blocker": e15_gate_blocker_from_status(e15),
        },
    }
    payload["playbook_phase"] = e15_playbook_phase_from_snapshot(payload)
    validate("pilot_e15_operator_snapshot.v1.json", payload)
    return payload