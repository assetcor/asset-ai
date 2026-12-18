"""Lecture worksheet ADR-0024 sur corpus (notes/)."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.contracts import validate

WORKSHEET_REL = Path("notes/adr_0024_worksheet.json")
CONTRIBUTION_CHECKLIST_SIGNED_REL = Path(
    "notes/pilot_checklist_complements_contribution_worksheet_2026-12-15.json"
)


def adr_0024_corpus_worksheet_path(corpus_root: Path) -> Path:
    return corpus_root / WORKSHEET_REL


def load_adr_0024_corpus_worksheet(corpus_root: Path) -> dict | None:
    path = adr_0024_corpus_worksheet_path(corpus_root)
    if not path.is_file():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    validate("pilot_adr_0024_worksheet_record.v1.json", payload)
    return payload


def contribution_checklist_relative_path(corpus_root: Path) -> str | None:
    """Checklist contribution signée sur corpus après option A ADR-0024."""
    worksheet = load_adr_0024_corpus_worksheet(corpus_root)
    if worksheet is None or worksheet["decision"] != "accept_for_pilot":
        return None
    path = corpus_root / CONTRIBUTION_CHECKLIST_SIGNED_REL
    if not path.is_file():
        return None
    return CONTRIBUTION_CHECKLIST_SIGNED_REL.as_posix()