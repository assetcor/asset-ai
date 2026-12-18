"""E2E — dry-run append bundle sur corpus déposé (journal vide)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
)

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
BUNDLE_SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_prepare_review_bundle.py"
DRY_SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_review_bundle_dry_run_append.sh"
CHECKLIST = REPO_ROOT / "tests/fixtures/pilot_checklist_rejeter.json"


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
def test_review_bundle_dry_run_append_on_deposited(deposited_corpus, tmp_path: Path):
    if deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("aucune revue en attente (post-E-15)")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    out_dir = tmp_path / "bundle"
    prep = subprocess.run(
        [
            sys.executable,
            str(BUNDLE_SCRIPT),
            "--decision",
            "rejeter",
            "--task-id-prefix",
            "2026121099",
            "--checklist",
            str(CHECKLIST),
            "--out-dir",
            str(out_dir),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert prep.returncode == 0, prep.stderr
    bundle = json.loads((out_dir / "bundle.json").read_text())
    assert bundle["item_count"] == 6
    dry = subprocess.run(
        ["bash", str(DRY_SCRIPT), str(out_dir)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert dry.returncode == 0, dry.stdout + dry.stderr
    assert "dry-run bundle OK" in dry.stdout