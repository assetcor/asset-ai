"""E2E — pilot_vague1_review_step.sh dry-run sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_review_step.sh"
NEXT_ACTION = REPO_ROOT / "scripts" / "pilot_vague1_next_action.py"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_vague1_review_step_dry_run(deposited_corpus):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    next_proc = subprocess.run(
        [sys.executable, str(NEXT_ACTION)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert next_proc.returncode == 0, next_proc.stderr
    action = json.loads(next_proc.stdout).get("action")
    if action is None:
        pytest.skip("file vague 1 vide (journal E-15 déjà rejoué)")
    result = subprocess.run(
        [
            "bash",
            str(SCRIPT),
            "--task-id",
            "task-202612159901",
            "--dry-run",
        ],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    assert "biens_hors_energie_label" in result.stdout
    assert "dry-run OK" in result.stdout