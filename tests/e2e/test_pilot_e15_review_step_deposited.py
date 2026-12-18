"""E2E — review_step.sh dry-run sur corpus déposé."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
)

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_review_step.sh"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


@pytest.mark.use_product_dated_decision
@pytest.mark.skipif(
    not dated_fiche_parcours_ready(),
    reason=DATED_FICHE_PARCOURS_SKIP_REASON,
)
def test_review_step_dry_run_on_deposited(deposited_corpus):
    if deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("file under_review vide (post-E-15)")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        ["bash", str(SCRIPT), "--task-id", "task-202612101799", "--dry-run"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "dry-run OK" in result.stdout
    assert "biens_hors_energie_label" in result.stdout