"""E2E — pilot_vague1_priorities.py sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import (
    PILOT_POST_E15_JOURNAL_LINES,
    deposited_post_e15_gate_clear,
    product_dated_expires_on,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_priorities.py"
CONTRIBUTION = "ck.inflation.contribution_to_hicp"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_vague1_priorities_on_deposited_corpus(deposited_corpus):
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
    validate("pilot_vague1_priorities.v1.json", payload)
    assert len(payload["theme_rules_deferred"]) == 2
    assert payload["dated"].get("expires_on") == product_dated_expires_on()
    assert isinstance(payload["dated"].get("days_until_expires_on"), int)
    if deposited_post_e15_gate_clear(deposited_corpus):
        assert payload["e15_outillage"]["journal_line_count"] == PILOT_POST_E15_JOURNAL_LINES
        assert payload["e15_outillage"]["review_decisions_pending"] == 0
        assert len(payload["review_queue"]) == 0
    else:
        assert payload["e15_outillage"]["journal_line_count"] == 0
        assert len(payload["review_queue"]) == PILOT_DEPOSITED_IN_REVIEW_COUNT
        contrib = next(
            row
            for row in payload["review_queue"]
            if row["canonical_key"] == CONTRIBUTION
        )
        assert contrib["review_notes"]
    if payload["dated"]["days_until_expires_on"] <= 3:
        assert payload["dated"].get("expires_on_alert") is True