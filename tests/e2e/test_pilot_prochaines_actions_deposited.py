"""E2E — pilot_prochaines_actions.sh sur corpus déposé."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_prochaines_actions.sh"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_prochaines_actions_on_deposited(deposited_corpus):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    combined = result.stdout + result.stderr
    assert result.returncode == 0, combined
    assert "pilot-prochaines-actions-humaines.md" in combined
    assert "pilot_operator_dashboard: OK" in combined
    assert "dashboard_attention" in combined or "attention " in combined