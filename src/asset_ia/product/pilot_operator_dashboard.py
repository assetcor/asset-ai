"""Tableau de bord opérateur : E-15 + vague 1 (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_operator_snapshot import operator_e15_snapshot
from asset_ia.product.pilot_vague1_corpus_checklists import (
    corpus_checklist_status_for_pilot,
)
from asset_ia.product.pilot_vague1_next_action import vague1_next_action_from_priorities
from asset_ia.product.pilot_vague1_operator_snapshot import operator_vague1_snapshot

_OPERATOR_DOCS = {
    "e15": "docs/produit/pilot-ipch-operateur-e15.md",
    "vague1": "docs/produit/vague1-kc06-operateur.md",
    "human_attention": "docs/produit/vague1-human-attention.md",
    "e15_vague1_parallel": "docs/produit/vague1-e15-files-paralleles.md",
    "vague1_dry_run": "docs/produit/vague1-dry-run-scripts.md",
    "quotidien": "docs/produit/pilot-operateur-quotidien.md",
    "produit_index": "docs/produit/pilot-produit-index.md",
    "prochaines_actions_humaines": "docs/produit/pilot-prochaines-actions-humaines.md",
    "fin_session_agent": "docs/produit/pilot-fin-session-agent.md",
    "publication_kc_handoff": "docs/produit/pilot-handoff-publication-kc.md",
    "publication_operateur": "docs/produit/vague1-publication-operateur.md",
}


def review_queue_head_alignment(
    *,
    e15_next: dict,
    vague1_next: dict,
) -> dict:
    e15_action = e15_next.get("action")
    v1_action = vague1_next.get("action")
    v1_key = v1_action.get("canonical_key") if v1_action else None
    if not e15_action or not v1_action:
        return {
            "aligned": False,
            "e15_canonical_key": None,
            "vague1_canonical_key": v1_key,
        }
    e15_key = e15_action.get("item_id")
    aligned = (
        e15_action.get("kind") == "review_decision"
        and e15_key is not None
        and e15_key == v1_key
    )
    return {
        "aligned": aligned,
        "e15_canonical_key": e15_key,
        "vague1_canonical_key": v1_key,
    }


def dashboard_attention(*, e15_phase: str, e15_blockers: bool, vague1_tags: list[str]) -> list[str]:
    tags = list(vague1_tags)
    if e15_blockers and e15_phase != "clear":
        tags.append(f"e15_playbook:{e15_phase}")
    return tags


def operator_dashboard_payload(corpus_root: Path) -> dict:
    e15 = operator_e15_snapshot(corpus_root)
    vague1 = operator_vague1_snapshot(corpus_root)
    playbook = e15["playbook_phase"]
    progress = e15["corpus"]["e15_progress"]
    pri = vague1["priorities"]
    phase = playbook["phase"]
    blockers = progress["human_blockers_remaining"]
    vague1_tags = vague1["human_attention"]
    corpus_chk = corpus_checklist_status_for_pilot(corpus_root)
    e15_next = e15["corpus"]["next_action"]
    vague1_next = vague1_next_action_from_priorities(pri, corpus_root=corpus_root)
    payload = {
        "e15": {
            "phase": phase,
            "playbook_doc": playbook["playbook_doc"],
            "operator_hint": playbook.get("operator_hint"),
            "human_blockers_remaining": blockers,
            "e15_progress": progress,
            "next_action": e15_next,
        },
        "vague1": {
            "human_attention": vague1_tags,
            "corpus_checklists_s52": {
                "all_present": corpus_chk["all_present"],
                "all_all_true": corpus_chk["all_all_true"],
            },
            "review_queue_count": len(pri["review_queue"]),
            "dated_expiry_severity": vague1["dated_expiry"]["severity"],
            "sd_decision_status": vague1["sd_decision"]["status"],
            "sd_transcription_gap_count": vague1["sd_decision"]["transcription_gap_count"],
            "next_action": vague1_next,
        },
        "review_queue_head": review_queue_head_alignment(
            e15_next=e15_next,
            vague1_next=vague1_next,
        ),
        "dashboard_attention": dashboard_attention(
            e15_phase=phase,
            e15_blockers=blockers,
            vague1_tags=vague1_tags,
        ),
        "operator_docs": dict(_OPERATOR_DOCS),
    }
    validate("pilot_operator_dashboard.v1.json", payload)
    return payload