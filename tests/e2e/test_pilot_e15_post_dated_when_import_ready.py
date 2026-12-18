"""E2E — après saisie fiche datée : K, prepare, phase (skip si expires_on absent)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
)
from asset_ia.product.pilot_e15_operator_snapshot import operator_e15_snapshot

REPO_ROOT = Path(__file__).resolve().parents[2]
PARCOURS_K = REPO_ROOT / "tests/e2e/test_parcours_k_hicp_dated_import.py"
CHECKLIST = REPO_ROOT / "tests/fixtures/pilot_checklist_rejeter.json"
PREPARE = REPO_ROOT / "scripts" / "pilot_e15_prepare_decision.py"
CHECKS = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


@pytest.mark.skipif(
    not dated_fiche_parcours_ready(),
    reason=DATED_FICHE_PARCOURS_SKIP_REASON,
)
def test_post_dated_snapshot_and_phase(deposited_corpus):
    snapshot = operator_e15_snapshot(deposited_corpus)
    validate("pilot_e15_operator_snapshot.v1.json", snapshot)
    assert snapshot["dated_fiche_product"]["import_ready"] is True
    phase = snapshot["playbook_phase"]["phase"]
    assert phase != "dated_fiche"
    assert phase in ("review_decision", "journal_stale", "clear")


@pytest.mark.skipif(
    not dated_fiche_parcours_ready(),
    reason=DATED_FICHE_PARCOURS_SKIP_REASON,
)
def test_post_dated_parcours_k_and_checks(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    k = subprocess.run(
        [sys.executable, "-m", "pytest", str(PARCOURS_K), "-q"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
        cwd=str(REPO_ROOT),
    )
    assert k.returncode == 0, k.stdout + k.stderr
    checks = subprocess.run(
        ["bash", str(CHECKS)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert checks.returncode == 0, checks.stderr


@pytest.mark.skipif(
    not dated_fiche_parcours_ready(),
    reason=DATED_FICHE_PARCOURS_SKIP_REASON,
)
def test_post_dated_prepare_verify_journal_when_review_next(deposited_corpus):
    snapshot = operator_e15_snapshot(deposited_corpus)
    action = snapshot["corpus"]["next_action"].get("action")
    if action is None or action["kind"] != "review_decision":
        pytest.skip("next_action n'est pas review_decision (journal_stale ou clear)")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [
            sys.executable,
            str(PREPARE),
            "--decision",
            "rejeter",
            "--task-id",
            "task-202612101400",
            "--checklist",
            str(CHECKLIST),
            "--verify-journal",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["journal_dry_run_ok"] is True
    assert payload["next_action"]["item_id"] == action["item_id"]