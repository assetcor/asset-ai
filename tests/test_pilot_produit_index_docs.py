"""Liens docs cités dans pilot-produit-index.md."""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INDEX = REPO / "docs" / "produit" / "pilot-produit-index.md"


def _resolve_ref(ref: str) -> Path | None:
    if "{" in ref or ref == "ADR-0024":
        return None
    if ref.startswith("docs/") or ref.startswith("scripts/"):
        return REPO / ref
    if ref.endswith((".sh", ".py")):
        return REPO / "scripts" / ref
    if "*.md" in ref or ref.endswith("*.md"):
        return None
    if ref.endswith(".md"):
        return REPO / "docs" / "produit" / ref
    return None


def test_prochaines_actions_doc_exists():
    path = REPO / "docs" / "produit" / "pilot-prochaines-actions-humaines.md"
    assert path.is_file()


def test_produit_index_references_exist():
    text = INDEX.read_text(encoding="utf-8")
    refs = re.findall(r"`([^`]+)`", text)
    missing: list[str] = []
    for ref in refs:
        path = _resolve_ref(ref)
        if path is None:
            continue
        if not path.is_file():
            missing.append(ref)
    assert not missing, f"docs manquants: {missing}"