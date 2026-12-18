"""Scripts listés dans pilot-e15-cli-index existent."""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INDEX = REPO / "docs" / "produit" / "pilot-e15-cli-index.md"
_SCRIPTS = REPO / "scripts"


def test_cli_index_script_paths_exist():
    text = INDEX.read_text(encoding="utf-8")
    names = re.findall(r"`(pilot_[a-z0-9_]+\.(?:py|sh))`", text)
    assert names, "aucun script extrait de l'index"
    missing = [n for n in sorted(set(names)) if not (_SCRIPTS / n).is_file()]
    assert not missing, f"scripts absents: {missing}"