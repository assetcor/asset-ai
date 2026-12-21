"""CLI pilot_vague1_publication_relector_brief.py — garde corpus."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_publication_relector_brief.py"


def test_relector_brief_requires_corpus():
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


def test_relector_brief_on_deposited_corpus():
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
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    assert "Brief relecteur" in result.stdout
    assert "ck.inflation.contribution_to_hicp" in result.stdout
    assert "Checklist corpus" in result.stdout
    assert "Toutes présentes" in result.stdout