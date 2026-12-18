"""Parcours pilote IPCH — pipeline humain checks + décision + dry-run append."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready
from asset_ia.product.pilot_preflight import preflight_public, review_index

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKLIST_REJETER = REPO_ROOT / "tests/fixtures/pilot_checklist_rejeter.json"
CHECKS = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"
NEXT_ACTION = REPO_ROOT / "scripts" / "pilot_e15_next_action.py"
PREPARE = REPO_ROOT / "scripts" / "pilot_e15_prepare_decision.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_human_precheck_pipeline_without_journal_write(deposited_corpus):
    before = preflight_public(deposited_corpus)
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

    next_action = subprocess.run(
        [sys.executable, str(NEXT_ACTION)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert next_action.returncode == 0, next_action.stderr
    next_block = json.loads(next_action.stdout)
    dated_ready = dated_fiche_parcours_ready()
    task_id = "task-202612071300"
    if dated_ready:
        if deposited_post_e15_gate_clear(deposited_corpus):
            pytest.skip("file under_review vide (post-E-15)")
        assert next_block["action"]["kind"] == "review_decision"
        item_id = next_block["action"]["item_id"]
        prepare = subprocess.run(
            [
                sys.executable,
                str(PREPARE),
                "--decision",
                "rejeter",
                "--task-id",
                task_id,
                "--checklist",
                str(CHECKLIST_REJETER),
                "--verify-journal",
            ],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert prepare.returncode == 0, prepare.stderr
        prepare_payload = json.loads(prepare.stdout)
        assert prepare_payload["journal_dry_run_ok"] is True
        message = prepare_payload["decision_message"]
    else:
        assert next_block["action"]["kind"] == "dated_fiche"
        prepare = subprocess.run(
            [
                sys.executable,
                str(PREPARE),
                "--decision",
                "rejeter",
                "--task-id",
                task_id,
                "--checklist",
                str(CHECKLIST_REJETER),
            ],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert prepare.returncode == 1
        assert "fiche datée" in prepare.stderr
        assert "operator_hint:" in prepare.stderr

        index = review_index(deposited_corpus)
        item_id = index["in_review"][0]
        decision = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "pilot_review_decision.py"),
                "--item-id",
                item_id,
                "--decision",
                "rejeter",
                "--task-id",
                task_id,
                "--checklist",
                str(CHECKLIST_REJETER),
            ],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert decision.returncode == 0, decision.stderr
        message = json.loads(decision.stdout)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        json.dump(message, handle)
        message_path = handle.name
    try:
        dry = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "pilot_review_journal_append.py"),
                "--dry-run",
                "--message",
                message_path,
            ],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert dry.returncode == 0, dry.stderr
        assert dry.stdout.strip() == "dry-run ok"
    finally:
        Path(message_path).unlink(missing_ok=True)

    after = preflight_public(deposited_corpus)
    assert after == before


def test_double_preflight_public_stable_on_deposited(deposited_corpus):
    first = preflight_public(deposited_corpus)
    second = preflight_public(deposited_corpus)
    assert first == second
    assert first["screen_digests_aligned"] is True