"""E2E — pilot_e15_status sur corpus déposé (post-levée E-15 ou pristine)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_PATH
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready, e15_status

from tests.e2e.pilot_deposited_helpers import (
    PILOT_POST_E15_JOURNAL_LINES,
    deposited_post_e15_gate_clear,
)

REPO_ROOT = Path(__file__).resolve().parents[2]


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_e15_status_on_deposited_corpus(deposited_corpus):
    block = e15_status(deposited_corpus)
    validate("pilot_e15_status.v1.json", block)
    assert block["dated_fiche"]["import_ready"] is dated_fiche_parcours_ready()
    assert block["strict_preflight_ok"] is True
    assert block["screen_digests_aligned"] is True
    if deposited_post_e15_gate_clear(deposited_corpus):
        assert block["pristine_deposited"] is False
        assert block["review"]["journal_line_count"] == PILOT_POST_E15_JOURNAL_LINES
        assert block["review"]["in_review_count"] == 0
        assert block["human_blockers_remaining"] is False
    else:
        assert block["pristine_deposited"] is True
        assert block["review"]["journal_line_count"] == 0
        assert block["review"]["in_review_count"] == PILOT_DEPOSITED_IN_REVIEW_COUNT
        assert block["human_blockers_remaining"] is True

    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_e15_status.py")],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    assert cli == block