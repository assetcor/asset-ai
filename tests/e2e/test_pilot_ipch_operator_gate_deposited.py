"""E2E — entrée opérateur : checks OK, gate humain en attente (code 4)."""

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
from asset_ia.product.pilot_hicp_checks_bundle import parse_pilot_hicp_checks_stdout

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear
from tests.pilot_gate_stderr import gate_blocker_from_stderr

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKS = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"
GATE = REPO_ROOT / "scripts" / "pilot_e15_gate.py"
SNAPSHOT = REPO_ROOT / "scripts" / "pilot_e15_operator_snapshot.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_checks_ok_then_gate_human_blocked(deposited_corpus):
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
    gate_ok = subprocess.run(
        [sys.executable, str(GATE)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert gate_ok.returncode == 0, gate_ok.stderr
    gate_human = subprocess.run(
        [sys.executable, str(GATE), "--require-human-clear"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert gate_human.returncode == 0, gate_human.stderr
        return
    assert gate_human.returncode == 4
    assert "operator_hint:" in gate_human.stderr
    hint = gate_blocker_from_stderr(gate_human.stderr)
    validate("pilot_e15_gate_blocker.v1.json", hint)
    progress = hint["progress"]
    assert progress["human_blockers_remaining"] is True
    dated_ready = dated_fiche_parcours_ready()
    assert progress["human_actions_count"] >= (6 if dated_ready else 7)
    assert hint["next_action"]["action"]["kind"] == (
        "review_decision" if dated_ready else "dated_fiche"
    )


def test_operator_entry_snapshot_checks_gate_aligned(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    snap_run = subprocess.run(
        [sys.executable, str(SNAPSHOT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert snap_run.returncode == 0, snap_run.stderr
    snapshot = json.loads(snap_run.stdout)
    validate("pilot_e15_operator_snapshot.v1.json", snapshot)
    checks = subprocess.run(
        ["bash", str(CHECKS)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert checks.returncode == 0, checks.stderr
    blocks = parse_pilot_hicp_checks_stdout(checks.stdout)
    corpus = snapshot["corpus"]
    assert corpus["e15_status"] == blocks["e15_status"]
    assert corpus["human_actions"] == blocks["human_actions"]
    assert corpus["e15_progress"] == blocks["e15_progress"]
    assert corpus["next_action"] == blocks["next_action"]
    gate_human = subprocess.run(
        [sys.executable, str(GATE), "--require-human-clear"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert gate_human.returncode == 0, gate_human.stderr
        assert snapshot["playbook_phase"]["phase"] == "clear"
    else:
        assert gate_human.returncode == 4
        assert "operator_hint:" in gate_human.stderr
        hint = gate_blocker_from_stderr(gate_human.stderr)
        assert hint == corpus["gate_blocker"]
        playbook_hint = snapshot["playbook_phase"]["operator_hint"]
        assert playbook_hint in gate_human.stderr
        dated_ready = dated_fiche_parcours_ready()
        assert snapshot["playbook_phase"]["phase"] == (
            "review_decision" if dated_ready else "dated_fiche"
        )
    dated_ready = dated_fiche_parcours_ready()
    assert snapshot["dated_fiche_product"]["import_ready"] is dated_ready