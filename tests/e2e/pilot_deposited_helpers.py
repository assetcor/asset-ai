"""État attendu du corpus IPCH déposé (post-cycle E-15 déc. 2026)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.product.dated_parametre import load_dated_parametre_decision
from asset_ia.product.pilot_e15_progress import e15_progress

PILOT_POST_E15_JOURNAL_LINES = 6
PILOT_KC_VALIDATION_JOURNAL_LINES = 6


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


def deposited_kc_six_validated(corpus_root: Path) -> bool:
    from asset_ia.product.pilot_kc_validation_journal import journal_path

    path = journal_path(corpus_root)
    if not path.is_file():
        return False
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return len(lines) >= PILOT_KC_VALIDATION_JOURNAL_LINES


def assert_review_packets_screen_alignment(packets: list[dict]) -> None:
    from asset_ia.product.hicp_pilot import SCREEN_DIGESTS

    for row in packets:
        key = row["canonical_key"]
        screen = SCREEN_DIGESTS.get(key)
        if screen is None:
            continue
        if row["status"] == "under_review":
            assert row["aligned_with_screen"] is True
            assert row["packet_hash"] == screen
        elif row["status"] == "validated":
            assert row["aligned_with_screen"] is False
            assert row["screen_digest"] == screen