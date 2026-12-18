"""E2E — pilot_e15_ecart_code_hint.py sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import (
    PILOT_POST_E15_JOURNAL_LINES,
    deposited_post_e15_gate_clear,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_ecart_code_hint.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_ecart_code_hint_on_deposited_corpus(deposited_corpus, monkeypatch):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    validate("pilot_e15_ecart_code_hint.v1.json", payload)
    assert payload["ecart_id"] == "E-15"
    if deposited_post_e15_gate_clear(deposited_corpus):
        assert payload["gate_clear"] is True
        assert payload["progress"]["journal_line_count"] == PILOT_POST_E15_JOURNAL_LINES
        assert "journal 6/6" in payload["suggested_code"]
        assert "levée outillage E-15" in payload["suggested_code"]
    else:
        assert payload["gate_clear"] is False
        assert payload["progress"]["journal_line_count"] == 0
        assert "journal 0/6" in payload["suggested_code"]
        assert "levée decision_humaine" in payload["suggested_code"]