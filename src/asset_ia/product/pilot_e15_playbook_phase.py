"""Phase courante du playbook E-15 (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
_PLAYBOOK_DATÉ = "docs/produit/pilot-e15-apres-saisie-datee.md"
_PLAYBOOK_OUVERT = "docs/produit/pilot-ipch-operateur-e15.md"
_OPERATOR_HINTS = {
    "clear": "E-15 levé côté outillage ; poursuivre publication vague 1 selon specs",
    "dated_fiche": (
        "Renseigner docs/produit/dated_parametre_ipch.json "
        "(source, recorded_at, expires_on lue sur primaire), rebuild, parcours K"
    ),
    "review_decision": (
        "pilot_e15_prepare_decision.py --verify-journal puis "
        "pilot_review_journal_append.py (dry-run puis append)"
    ),
    "journal_stale": "Corriger lignes journal périmées (review_journal_hints) avant nouvelle décision",
}


def e15_playbook_phase_from_snapshot(snapshot: dict) -> dict:
    corpus = snapshot["corpus"]
    e15 = corpus["e15_status"]
    next_block = corpus["next_action"]
    dated = snapshot["dated_fiche_product"]
    if not e15["human_blockers_remaining"]:
        phase = "clear"
    else:
        action = next_block.get("action")
        if action is None:
            raise AssetError(PRECONDITION_FAILED, "blockers humains sans action suivante")
        kind = action["kind"]
        if kind not in ("dated_fiche", "review_decision", "journal_stale"):
            raise AssetError(PRECONDITION_FAILED, "action playbook non reconnue")
        phase = kind
    playbook_doc = _PLAYBOOK_DATÉ if dated["import_ready"] else _PLAYBOOK_OUVERT
    payload = {
        "phase": phase,
        "human_blockers_remaining": e15["human_blockers_remaining"],
        "dated_fiche_import_ready": dated["import_ready"],
        "next_action": next_block.get("action"),
        "remaining_count": next_block["remaining_count"],
        "playbook_doc": playbook_doc,
        "operator_hint": _OPERATOR_HINTS[phase],
    }
    validate("pilot_e15_playbook_phase.v1.json", payload)
    return payload


def e15_playbook_phase(corpus_root: Path) -> dict:
    from asset_ia.product.pilot_e15_operator_snapshot import operator_e15_snapshot

    return operator_e15_snapshot(corpus_root)["playbook_phase"]