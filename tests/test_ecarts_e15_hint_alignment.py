"""Cohérence ecarts.json E-15 ↔ suggested_code (cœur métier)."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

REPO_ROOT = Path(__file__).resolve().parents[1]
ECARTS = REPO_ROOT / "docs" / "specs" / "ecarts.json"
HINT_SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_ecart_code_hint.py"


def _e15_code() -> str:
    data = json.loads(ECARTS.read_text(encoding="utf-8"))
    return next(item for item in data["gaps"] if item["id"] == "E-15")["code"]


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_ecarts_e15_matches_hint_progress_fields(deposited_corpus):
    code = _e15_code()
    match = re.search(r"(\d+) pass / (\d+) skip", code)
    assert match, "compteurs pytest manquants dans ecarts E-15"
    suite_note = f"{match.group(1)} pass / {match.group(2)} skip (sync test)"
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
        "PILOT_ECART_SUITE_NOTE": suite_note,
    }
    result = subprocess.run(
        [sys.executable, str(HINT_SCRIPT)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    hint = json.loads(result.stdout)
    assert hint["gate_clear"] is True
    assert hint["progress"]["journal_line_count"] == 6
    assert hint["progress"]["review_decisions_pending"] == 0
    suggested = hint["suggested_code"]
    for needle in ("vague1", "journal 6/6", "levée outillage E-15"):
        assert needle in code
        assert needle in suggested
    assert match.group(1) + " pass" in suggested