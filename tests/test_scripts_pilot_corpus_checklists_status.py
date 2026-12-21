"""CLI pilot_vague1_corpus_checklists_status.py — rapide, sans rebuild."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_corpus_checklists_status.py"
SCRIPT_SH = REPO_ROOT / "scripts" / "pilot_vague1_corpus_checklists_status.sh"


def test_corpus_checklists_status_shell_requires_corpus():
    env = {k: v for k, v in os.environ.items() if k != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        ["bash", str(SCRIPT_SH)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2


def test_corpus_checklists_status_requires_corpus():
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


def test_corpus_checklists_status_on_deposited_corpus():
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "")
    if not raw or not Path(raw).is_dir():
        import pytest

        pytest.skip("corpus déposé absent")
    env = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src")}
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert len(payload["rows"]) == 6
    assert payload["all_present"] is True