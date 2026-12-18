"""CLI pilot_e15_review_six.sh — dry-run par défaut."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_review_six.sh"


def test_review_six_requires_corpus():
    env = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src")}
    env.pop("ASSET_IA_CORPUS_ROOT", None)
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT" in result.stderr