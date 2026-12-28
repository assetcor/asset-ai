"""CLI pilot_option_a_surveillance.sh — garde corpus."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_option_a_surveillance.sh"


def test_option_a_surveillance_requires_corpus():
    env = {k: v for k, v in os.environ.items() if k != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        ["bash", str(SCRIPT), "--quick"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT" in result.stderr


def test_option_a_install_cron_exits_zero():
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": os.environ.get(
            "ASSET_IA_CORPUS_ROOT", "/tmp/pilot-corpus-unused"
        ),
    }
    result = subprocess.run(
        ["bash", str(SCRIPT), "--install-cron"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "crontab" in result.stdout.lower() or "0 8" in result.stdout