"""CLI pilot_e15_verify_outillage.sh — sans corpus déposé."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_verify_outillage.sh"


def test_verify_outillage_runs_without_deposited_corpus():
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
    }
    env.pop("ASSET_IA_CORPUS_ROOT", None)
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "pilot_e15_verify_outillage: OK" in result.stdout
    assert "== blocker summary ==" in result.stdout
    from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

    ready = dated_fiche_parcours_ready()
    assert f'"import_ready": {str(ready).lower()}' in result.stdout
    assert "smoke corpus : ASSET_IA_CORPUS_ROOT absent" in result.stdout