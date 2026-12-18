"""File de revue vague 1 (KC-06, hors décision)."""

from __future__ import annotations

from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.hicp_import import THEME_ONLY
from asset_ia.product.pilot_e15_progress import e15_progress
from asset_ia.product.pilot_hicp_sd_reverify import reverify_deposited_sd
from asset_ia.product.dated_parametre import load_dated_parametre_decision
from asset_ia.product.pilot_kc06_coverage import kc06_coverage_payload

CONTRIBUTION_KEY = "ck.inflation.contribution_to_hicp"
SD_NOTE = "SD: transcription_gaps énergie 2026-09 (vague1-kc06-operateur.md)"
DATED_EXPIRY_ALERT_WITHIN_DAYS = 3


def dated_expiry_flags(days_until: int | None) -> dict[str, bool]:
    if days_until is None:
        return {}
    if days_until < 0:
        return {"expires_on_past_due": True}
    if days_until <= DATED_EXPIRY_ALERT_WITHIN_DAYS:
        return {"expires_on_alert": True}
    return {}


def vague1_priorities_payload(corpus_root: Path) -> dict:
    kc06 = kc06_coverage_payload(corpus_root)
    sd = reverify_deposited_sd(corpus_root)
    e15 = e15_progress(corpus_root)
    by_key = {row["canonical_key"]: row for row in kc06["rows"]}
    review_queue = []
    for order, key in enumerate(kc06["in_review"], start=1):
        entry = {
            "order": order,
            "canonical_key": key,
            "kc06_ready": by_key[key]["kc06_ready"],
        }
        notes = []
        if key == CONTRIBUTION_KEY and sd["transcription_gaps"]:
            notes.append(SD_NOTE)
        if notes:
            entry["review_notes"] = notes
        review_queue.append(entry)
    theme_deferred = []
    for key in sorted(THEME_ONLY):
        row = by_key[key]
        theme_deferred.append(
            {
                "canonical_key": key,
                "kc06_ready": row["kc06_ready"],
                "defer_reason": (
                    "règle thème sans preuve externe ; hors file à six ; "
                    "KC-06 non atteint tant qu'aucune preuve n'est liée"
                ),
            }
        )
    dated_block = {
        "canonical_key": kc06["dated_canonical_key"],
        "kc06_ready": kc06["dated_kc06_ready"],
    }
    product_dated = load_dated_parametre_decision()
    if product_dated is not None:
        dated_block["expires_on"] = product_dated["expires_on"]
        dated_block["recorded_at"] = product_dated["recorded_at"]
        days_until = (
            date.fromisoformat(product_dated["expires_on"])
            - datetime.now(timezone.utc).date()
        ).days
        dated_block["days_until_expires_on"] = days_until
        dated_block.update(dated_expiry_flags(days_until))
    payload = {
        "dated": dated_block,
        "e15_outillage": {
            "human_blockers_remaining": e15["human_blockers_remaining"],
            "journal_line_count": e15["journal_line_count"],
            "review_decisions_pending": e15["review_decisions_pending"],
        },
        "sd_transcription_gap_count": len(sd["transcription_gaps"]),
        "review_queue": review_queue,
        "theme_rules_deferred": theme_deferred,
    }
    validate("pilot_vague1_priorities.v1.json", payload)
    return payload