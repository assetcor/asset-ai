"""CLI pilot_vague1_sd_decision_hint.py — garde corpus."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_sd_decision_hint.py"


def test_sd_decision_hint_requires_corpus():
    env = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src")}
    env.pop("ASSET_IA_CORPUS_ROOT", None)
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT" in result.stderr