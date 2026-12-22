"""Garde ASSET_IA_CORPUS_ROOT — pilot_kc_validation_step.sh."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_kc_validation_step.sh"


def test_kc_validation_step_requires_corpus():
    env = {k: v for k, v in os.environ.items() if k != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        [
            "bash",
            str(SCRIPT),
            "--item-id",
            "ck.inflation.biens_hors_energie_label",
            "--task-id",
            "task-202612221600",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT requis" in result.stderr