"""État attendu du corpus IPCH déposé (post-cycle E-15 déc. 2026)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.product.dated_parametre import load_dated_parametre_decision
from asset_ia.product.pilot_e15_progress import e15_progress

PILOT_POST_E15_JOURNAL_LINES = 6


def deposited_post_e15_gate_clear(corpus_root: Path) -> bool:
    progress = e15_progress(corpus_root)
    return (
        progress["journal_line_count"] >= PILOT_POST_E15_JOURNAL_LINES
        and progress["review_decisions_pending"] == 0
        and not progress["human_blockers_remaining"]
    )


def product_dated_expires_on() -> str:
    decision = load_dated_parametre_decision()
    assert decision is not None
    return decision["expires_on"]