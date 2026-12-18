"""Pré-vol publication KC vague 1 (lecture seule, sans validated agent)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_operator_snapshot import operator_e15_snapshot
from asset_ia.product.pilot_kc06_coverage import kc06_coverage_payload
from asset_ia.product.pilot_vague1_dated_expiry_hint import dated_expiry_hint_payload
from asset_ia.product.pilot_vague1_priorities import vague1_priorities_payload

OPERATOR_DOC = "docs/produit/vague1-publication-operateur.md"

VAGUE1_PUBLICATION_SIX_KEYS: tuple[str, ...] = (
    "ck.inflation.biens_hors_energie_label",
    "ck.inflation.classification_break",
    "ck.inflation.contribution_to_hicp",
    "ck.inflation.cutoff_september_2026",
    "ck.inflation.hicp_euro_area",
    "ck.inflation.non_energy_components_label",
)


def _six_fiches_snapshot(rows_by_key: dict[str, dict]) -> list[dict]:
    out = []
    for order, key in enumerate(VAGUE1_PUBLICATION_SIX_KEYS, start=1):
        row = rows_by_key[key]
        out.append(
            {
                "order": order,
                "canonical_key": key,
                "status": row["status"],
                "kc06_ready": row["kc06_ready"],
                "kc_ready_for_review": row["status"] in {"candidate", "under_review"},
            }
        )
    return out


def publication_preflight_payload(corpus_root: Path) -> dict:
    e15 = operator_e15_snapshot(corpus_root)
    phase = e15["playbook_phase"]["phase"]
    progress = e15["corpus"]["e15_progress"]
    pri = vague1_priorities_payload(corpus_root)
    kc06 = kc06_coverage_payload(corpus_root)
    dated_hint = dated_expiry_hint_payload(corpus_root)
    rows_by_key = {row["canonical_key"]: row for row in kc06["rows"]}
    missing = [key for key in VAGUE1_PUBLICATION_SIX_KEYS if key not in rows_by_key]
    if missing:
        raise ValueError(f"fiches publication absentes du rebuild: {missing}")

    blockers: list[str] = []
    if phase != "clear":
        blockers.append(f"e15_phase:{phase}")
    if progress["human_blockers_remaining"]:
        blockers.append("e15_human_blockers_remaining")
    if progress["review_decisions_pending"]:
        blockers.append("e15_review_decisions_pending")
    if progress["publishable"]:
        blockers.append("publishable_true_inattendu_avant_kc")
    if pri["review_queue"]:
        blockers.append("vague1_review_queue_non_vide")
    dated_severity = dated_hint["severity"]
    if dated_severity in {"missing", "past_due"}:
        blockers.append(f"dated_expiry:{dated_severity}")

    six = _six_fiches_snapshot(rows_by_key)
    validated = [row for row in six if row["status"] == "validated"]
    pending_validation = [row["canonical_key"] for row in six if row["status"] != "validated"]

    payload = {
        "operator_doc": OPERATOR_DOC,
        "ready_for_kc_publication_review": not blockers,
        "blockers": blockers,
        "e15_phase": phase,
        "publishable": progress["publishable"],
        "dated_expiry_severity": dated_severity,
        "dated_expires_on": dated_hint.get("expires_on"),
        "sd_transcription_gap_count": pri["sd_transcription_gap_count"],
        "six_fiches": six,
        "kc_validated_count": len(validated),
        "kc_pending_validation_keys": pending_validation,
    }
    validate("pilot_vague1_publication_preflight.v1.json", payload)
    return payload