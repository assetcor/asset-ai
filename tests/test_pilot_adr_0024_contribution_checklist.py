"""Checklist contribution après worksheet option A."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.product.pilot_adr_0024_corpus_worksheet import (
    CONTRIBUTION_CHECKLIST_SIGNED_REL,
    WORKSHEET_REL,
    contribution_checklist_relative_path,
)
from asset_ia.product.pilot_vague1_next_action import default_checklist_fixture


def test_contribution_checklist_uses_corpus_when_option_a(tmp_path: Path):
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / WORKSHEET_REL.name).write_text(
        json.dumps(
            {
                "adr_id": "ADR-0024",
                "decision": "accept_for_pilot",
                "recorded_at": "2026-12-15T18:00:00+00:00",
                "rationale": "test",
                "canonical_key": "ck.inflation.contribution_to_hicp",
                "transcription_gap_count_at_decision": 2,
            }
        ),
        encoding="utf-8",
    )
    (notes / CONTRIBUTION_CHECKLIST_SIGNED_REL.name).write_text("{}", encoding="utf-8")
    rel = contribution_checklist_relative_path(tmp_path)
    assert rel == CONTRIBUTION_CHECKLIST_SIGNED_REL.as_posix()
    assert default_checklist_fixture(
        "ck.inflation.contribution_to_hicp", corpus_root=tmp_path
    ) == rel


def test_contribution_checklist_fallback_without_worksheet(tmp_path: Path):
    assert contribution_checklist_relative_path(tmp_path) is None
    assert default_checklist_fixture(
        "ck.inflation.contribution_to_hicp", corpus_root=tmp_path
    ).endswith("contribution_worksheet.json")