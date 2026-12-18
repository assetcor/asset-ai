"""CLI pilot_vague1_publication_packet_index.py — garde corpus."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_publication_packet_index.py"


def test_publication_packet_index_requires_corpus():
    env = {k: v for k, v in os.environ.items() if k != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT" in result.stderr