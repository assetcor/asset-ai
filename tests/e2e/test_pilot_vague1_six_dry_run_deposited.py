"""E2E — pilot_vague1_six_dry_run.sh (lent, corpus déposé)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_six_dry_run.sh"
PRIORITIES = REPO_ROOT / "scripts" / "pilot_vague1_priorities.py"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def _review_queue_remaining(corpus: Path) -> int:
    env = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src"), "ASSET_IA_CORPUS_ROOT": str(corpus)}
    proc = subprocess.run(
        [sys.executable, str(PRIORITIES)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    return int(json.loads(proc.stdout).get("review_queue_remaining", 0))


def test_six_dry_run_all_under_review(deposited_corpus):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    remaining = _review_queue_remaining(deposited_corpus)
    result = subprocess.run(
        ["bash", str(SCRIPT), "--prefix", "2026121597"],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    assert "pilot_vague1_six_dry_run: OK" in result.stdout
    if remaining == 0:
        assert "0 fiche under_review" in result.stdout
    else:
        assert result.stdout.count("dry-run OK") == 6