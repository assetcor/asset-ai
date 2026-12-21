"""E2E — pilot_vague1_operator_snapshot.py sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_operator_snapshot.py"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_vague1_operator_snapshot_deposited(deposited_corpus):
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
    validate("pilot_vague1_operator_snapshot.v1.json", payload)
    severity = payload["dated_expiry"].get("severity")
    tags = payload["human_attention"]
    if severity == "alert":
        assert "dated_expiry:alert" in tags
    elif severity == "missing":
        assert "dated_expiry:missing" in tags
    elif severity == "past_due":
        assert "dated_expiry:past_due" in tags
    sd_tags = [t for t in tags if t.startswith("sd_adr_0024:")]
    assert sd_tags in (
        ["sd_adr_0024:decision_pending"],
        ["sd_adr_0024:accepted_for_pilot"],
    )
    kc_ws = [t for t in tags if t.startswith("kc_publication:worksheets_")]
    assert kc_ws == ["kc_publication:worksheets_s52_complete"]
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert "e15_journal:pending" not in tags
    else:
        assert "e15_journal:pending" in tags