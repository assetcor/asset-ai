"""CLI pilot_pytest_full.sh — garde corpus."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_pytest_full.sh"


def test_pilot_pytest_full_requires_corpus():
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


def test_pilot_pytest_full_starts_without_extra_args():
    """macOS bash 3.2 : pas d'« unbound variable » quand EXTRA est vide."""
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "")
    if not raw:
        import pytest

        pytest.skip("ASSET_IA_CORPUS_ROOT requis")
    env = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src"), "ASSET_IA_CORPUS_ROOT": raw}
    result = subprocess.run(
        ["bash", str(SCRIPT), "--no-log", "--", "--collect-only", "-q"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    assert "unbound variable" not in result.stderr
    assert result.returncode == 0, result.stderr[-500:]


def test_pilot_pytest_full_help():
    result = subprocess.run(
        ["bash", str(SCRIPT), "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "Usage" in result.stderr