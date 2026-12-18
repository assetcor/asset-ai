"""pilot_pytest_quick.sh exclut uniquement l'e2e six dry-run."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SIX = "tests/e2e/test_pilot_vague1_six_dry_run_deposited.py"


def _collect_count(extra: list[str]) -> int:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q", *extra],
        cwd=REPO,
        capture_output=True,
        text=True,
        env={**__import__("os").environ, "PYTHONPATH": str(REPO / "src")},
        check=False,
    )
    assert result.returncode == 0, result.stderr
    lines = [ln for ln in result.stdout.splitlines() if "::" in ln]
    return len(lines)


def test_quick_scope_excludes_one_e2e():
    full = _collect_count([])
    quick = _collect_count(["--ignore", SIX])
    assert full - quick == 1