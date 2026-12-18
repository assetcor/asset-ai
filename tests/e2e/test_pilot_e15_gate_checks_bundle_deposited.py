"""E2E — gate blocker = 5ᵉ/6ᵉ JSON du bundle checks (même rebuild logique)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_hicp_checks_bundle import parse_pilot_hicp_checks_stdout

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear
from tests.pilot_gate_stderr import gate_blocker_from_stderr

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKS = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"
GATE = REPO_ROOT / "scripts" / "pilot_e15_gate.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_gate_stderr_matches_checks_progress_and_next_action(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    checks = subprocess.run(
        ["bash", str(CHECKS)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert checks.returncode == 0, checks.stderr
    blocks = parse_pilot_hicp_checks_stdout(checks.stdout)
    gate = subprocess.run(
        [sys.executable, str(GATE), "--require-human-clear"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert gate.returncode == 0, gate.stderr
        return
    assert gate.returncode == 4
    assert "operator_hint:" in gate.stderr
    hint = gate_blocker_from_stderr(gate.stderr)
    validate("pilot_e15_gate_blocker.v1.json", hint)
    assert hint["progress"] == blocks["e15_progress"]
    assert hint["next_action"] == blocks["next_action"]