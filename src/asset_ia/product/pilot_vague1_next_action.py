"""Prochaine revue vague 1 suggérée (KC-06, lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_adr_0024_corpus_worksheet import (
    contribution_checklist_relative_path,
)
from asset_ia.product.pilot_vague1_priorities import CONTRIBUTION_KEY, vague1_priorities_payload

_CHECKLIST_DOC = "docs/produit/pilot-checklist-s52-fr.md"
_RULES_CHECKLIST = "tests/fixtures/pilot_checklist_complements_generic_worksheet.json"
_DEFINITION_CHECKLIST = (
    "tests/fixtures/pilot_checklist_complements_definition_worksheet.json"
)
_CONTRIBUTION_CHECKLIST = (
    "tests/fixtures/pilot_checklist_complements_contribution_worksheet.json"
)
_ADR_SD = "docs/decisions/ADR-0024-sd-transcription-gaps-pilote.md"
_REVIEW_GUIDES: dict[str, str] = {
    "ck.inflation.biens_hors_energie_label": "docs/produit/vague1-revue-regles.md",
    "ck.inflation.classification_break": "docs/produit/vague1-revue-regles.md",
    "ck.inflation.contribution_to_hicp": "docs/produit/vague1-revue-contribution.md",
    "ck.inflation.cutoff_september_2026": "docs/produit/vague1-revue-regles.md",
    "ck.inflation.hicp_euro_area": "docs/produit/vague1-revue-definition.md",
    "ck.inflation.non_energy_components_label": "docs/produit/vague1-revue-regles.md",
}


def default_checklist_fixture(
    canonical_key: str, *, corpus_root: Path | None = None
) -> str:
    if canonical_key == CONTRIBUTION_KEY:
        if corpus_root is not None:
            signed = contribution_checklist_relative_path(corpus_root)
            if signed is not None:
                return signed
        return _CONTRIBUTION_CHECKLIST
    if canonical_key == "ck.inflation.hicp_euro_area":
        return _DEFINITION_CHECKLIST
    return _RULES_CHECKLIST


def _action_from_queue_entry(entry: dict, *, corpus_root: Path | None = None) -> dict:
    key = entry["canonical_key"]
    action = {
        "kind": "vague1_review",
        "order": entry["order"],
        "canonical_key": key,
        "kc06_ready": entry["kc06_ready"],
        "review_guide_doc": _REVIEW_GUIDES[key],
        "checklist_doc": _CHECKLIST_DOC,
        "checklist_fixture": default_checklist_fixture(key, corpus_root=corpus_root),
        "cli_review_decision": (
            "python3 scripts/pilot_review_decision.py --item-id "
            + key
            + " --decision {complements|rejeter} --task-id <task-id> "
            + "--checklist <fichier.json>"
        ),
        "cli_journal_dry_run": (
            "python3 scripts/pilot_review_journal_append.py --dry-run --message <decision_message.json>"
        ),
    }
    notes = entry.get("review_notes")
    if notes:
        action["review_notes"] = list(notes)
    return action


def vague1_next_action_from_priorities(
    priorities: dict, *, corpus_root: Path | None = None
) -> dict:
    queue = priorities["review_queue"]
    sd_pending = priorities["sd_transcription_gap_count"] > 0
    chosen = (
        _action_from_queue_entry(queue[0], corpus_root=corpus_root) if queue else None
    )
    payload = {
        "action": chosen,
        "review_queue_remaining": len(queue),
        "sd_decision_pending": sd_pending,
        "sd_adr_doc": _ADR_SD if sd_pending else None,
    }
    validate("pilot_vague1_next_action.v1.json", payload)
    return payload


def vague1_next_action(corpus_root: Path) -> dict:
    return vague1_next_action_from_priorities(
        vague1_priorities_payload(corpus_root), corpus_root=corpus_root
    )