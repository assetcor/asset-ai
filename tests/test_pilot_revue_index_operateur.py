"""Garde — hub dossiers relecture opérateur (déc. 2026)."""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
HUB = REPO / "docs" / "rapports" / "pilot-revue-index-operateur-dec2026.md"


def test_revue_hub_links_resolve():
    text = HUB.read_text(encoding="utf-8")
    assert HUB.is_file()
    for ref in re.findall(r"\[`[^`]+`\]\(([^)]+)\)", text):
        if ref.startswith("../"):
            path = (HUB.parent / ref).resolve()
        elif ref.startswith("docs/"):
            path = REPO / ref
        else:
            path = (HUB.parent / ref).resolve()
        assert path.is_file(), ref