"""CLI pilot_pytest_quick.sh — garde corpus."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_pytest_quick.sh"


def test_pilot_pytest_quick_requires_corpus():
    env = {k: v for k, v in os.environ.items() if k != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT" in result.stderr


def test_pilot_pytest_quick_help():
    result = subprocess.run(
        ["bash", str(SCRIPT), "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "Usage" in result.stderr


def test_pilot_pytest_common_shell_syntax():
    common = REPO_ROOT / "scripts" / "pilot_pytest_common.sh"
    result = subprocess.run(
        ["bash", "-n", str(common)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr