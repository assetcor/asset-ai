"""E2E — pilot_e15_gate sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear
from tests.pilot_gate_stderr import gate_blocker_from_stderr

REPO_ROOT = Path(__file__).resolve().parents[2]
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


def test_e15_gate_strict_ok_without_human_flag(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(GATE), "--json"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["strict_preflight_ok"] is True
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    assert payload["human_blockers_remaining"] is (not post_e15)


def test_e15_gate_human_exit_on_deposited(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(GATE), "--require-human-clear"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert result.returncode == 0, result.stderr
        return
    assert result.returncode == 4
    assert "action humaine" in result.stderr
    assert "operator_hint:" in result.stderr
    hint = gate_blocker_from_stderr(result.stderr)
    validate("pilot_e15_gate_blocker.v1.json", hint)
    assert hint["progress"]["human_blockers_remaining"] is True
    assert hint["next_action"]["action"]["kind"] == (
        "review_decision" if dated_fiche_parcours_ready() else "dated_fiche"
    )