"""Vue opérateur vague 1 : priorités + hints datée / SD (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_vague1_dated_expiry_hint import dated_expiry_hint_payload
from asset_ia.product.pilot_vague1_priorities import vague1_priorities_payload
from asset_ia.product.pilot_vague1_corpus_checklists import (
    corpus_checklist_status_for_pilot,
)
from asset_ia.product.pilot_vague1_sd_decision_hint import sd_decision_hint_payload


def human_attention_tags(
    *,
    dated_expiry: dict,
    sd_decision: dict,
    e15_outillage: dict,
    corpus_checklists: dict | None = None,
) -> list[str]:
    tags: list[str] = []
    severity = dated_expiry.get("severity")
    if severity == "missing":
        tags.append("dated_expiry:missing")
    elif severity == "alert":
        tags.append("dated_expiry:alert")
    elif severity == "past_due":
        tags.append("dated_expiry:past_due")
    if sd_decision.get("status") == "decision_pending":
        corpus = sd_decision.get("corpus_worksheet") or {}
        if corpus.get("decision") == "accept_for_pilot":
            tags.append("sd_adr_0024:accepted_for_pilot")
        else:
            tags.append("sd_adr_0024:decision_pending")
    if e15_outillage.get("review_decisions_pending", 0) > 0:
        tags.append("e15_journal:pending")
    if corpus_checklists is not None:
        if not corpus_checklists.get("all_present"):
            tags.append("kc_publication:worksheets_missing")
        elif not corpus_checklists.get("all_all_true"):
            tags.append("kc_publication:worksheets_incomplete")
        else:
            tags.append("kc_publication:worksheets_s52_complete")
    return tags


def operator_vague1_snapshot(corpus_root: Path) -> dict:
    priorities = vague1_priorities_payload(corpus_root)
    dated_expiry = dated_expiry_hint_payload(corpus_root)
    sd_decision = sd_decision_hint_payload(corpus_root)
    corpus_checklists = corpus_checklist_status_for_pilot(corpus_root)
    payload = {
        "priorities": priorities,
        "dated_expiry": dated_expiry,
        "sd_decision": sd_decision,
        "human_attention": human_attention_tags(
            dated_expiry=dated_expiry,
            sd_decision=sd_decision,
            e15_outillage=priorities["e15_outillage"],
            corpus_checklists=corpus_checklists,
        ),
    }
    validate("pilot_vague1_operator_snapshot.v1.json", payload)
    return payload