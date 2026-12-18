"""E2E — pilot_kc06_coverage.py sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import DATED_KEY, PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_kc06_coverage.py"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_kc06_coverage_on_deposited_corpus(deposited_corpus):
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
    validate("pilot_kc06_coverage.v1.json", payload)
    by_key = {row["canonical_key"]: row for row in payload["rows"]}
    assert payload["dated_canonical_key"] == DATED_KEY
    assert payload["dated_kc06_ready"] is True
    assert by_key["ck.inflation.contribution_to_hicp"]["kc06_ready"] is True
    assert by_key["ck.inflation.no_causality"]["kc06_ready"] is False
    expected = 0 if deposited_post_e15_gate_clear(deposited_corpus) else PILOT_DEPOSITED_IN_REVIEW_COUNT
    assert len(payload["in_review"]) == expected