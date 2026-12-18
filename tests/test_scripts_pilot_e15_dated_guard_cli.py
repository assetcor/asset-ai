"""CLI pilot_e15_dated_parcours_guard.py."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_dated_parcours_guard import dated_parcours_guard_payload

REPO_ROOT = Path(__file__).resolve().parents[1]
GUARD = REPO_ROOT / "scripts" / "pilot_e15_dated_parcours_guard.py"


def test_dated_parcours_guard_cli_matches_library():
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        [sys.executable, str(GUARD)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    validate("pilot_e15_dated_parcours_guard.v1.json", payload)
    assert payload == dated_parcours_guard_payload()