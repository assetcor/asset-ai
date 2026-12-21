"""Garde ASSET_IA_CORPUS_ROOT — CLI vague 1 / dashboard."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"

_CLIS = (
    "pilot_vague1_priorities.py",
    "pilot_vague1_operator_snapshot.py",
    "pilot_vague1_dated_expiry_hint.py",
    "pilot_vague1_sd_decision_hint.py",
    "pilot_operator_dashboard.py",
    "pilot_vague1_next_action.py",
    "pilot_vague1_sd_decision_worksheet_template.py",
    "pilot_vague1_publication_preflight.py",
    "pilot_vague1_corpus_checklists_status.py",
)


def test_vague1_and_dashboard_clis_require_corpus():
    env = {k: v for k, v in os.environ.items() if k != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(SRC)
    for name in _CLIS:
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / name)],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 2, name
        assert "ASSET_IA_CORPUS_ROOT requis" in result.stderr, name