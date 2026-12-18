"""E2E — pilot_vague1_metier_dry_run.sh sur corpus déposé."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_metier_dry_run.sh"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_metier_dry_run_two_fiches(deposited_corpus):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    result = subprocess.run(
        ["bash", str(SCRIPT), "--prefix", "2026121598"],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    combined = result.stdout + result.stderr
    if deposited_post_e15_gate_clear(deposited_corpus):
        assert "file vide" in combined
        assert "pilot_vague1_metier_dry_run: OK" in combined
    else:
        assert result.stdout.count("dry-run OK") == 2
        assert "contribution_to_hicp" in result.stdout
        assert "hicp_euro_area" in result.stdout
        if (deposited_corpus / "notes/adr_0024_worksheet.json").is_file():
            assert "notes/pilot_checklist_complements_contribution" in result.stdout