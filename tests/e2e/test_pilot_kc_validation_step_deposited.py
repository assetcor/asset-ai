"""E2E — pilot_kc_validation_step.sh dry-run fiche 1 sur corpus déposé."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

from asset_ia.product.pilot_vague1_publication_preflight import VAGUE1_PUBLICATION_SIX_KEYS

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear
from tests.e2e.test_pilot_kc_validation_decision_deposited import _candidate_key_for_kc_dry_run

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_kc_validation_step.sh"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_kc_validation_step_dry_run_fiche1(deposited_corpus):
    if not deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("corpus pas en état post-E-15 gate clear")
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    item_id = _candidate_key_for_kc_dry_run(deposited_corpus)
    result = subprocess.run(
        [
            "bash",
            str(SCRIPT),
            "--item-id",
            item_id,
            "--task-id",
            "task-202612221600",
        ],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "dry-run OK" in result.stdout