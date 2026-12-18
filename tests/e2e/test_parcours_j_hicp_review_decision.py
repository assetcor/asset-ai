"""Parcours pilote IPCH — script décision revue (JSON catalogue, sans dispatch)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.messages import accept
from asset_ia.product.hicp_pilot import (
    SCREEN_PATH,
    build_pilot_candidates,
    pilot_governance,
    pilot_review_decision_from_corpus,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKLIST_REJETER = REPO_ROOT / "tests/fixtures/pilot_checklist_rejeter.json"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_pilot_review_decision_cli_matches_in_process_builder(deposited_corpus):
    governance = pilot_governance()
    status = build_pilot_candidates(governance, corpus_root=deposited_corpus)
    if len(status["in_review"]) < 1:
        pytest.skip("file under_review vide (post-E-15)")
    item_id = status["in_review"][0]
    task_id = "task-202611250201"
    checklist = json.loads(CHECKLIST_REJETER.read_text(encoding="utf-8"))
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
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
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    accept(cli)
    expected = pilot_review_decision_from_corpus(
        deposited_corpus,
        item_id=item_id,
        decision="rejeter",
        task_id=task_id,
        checklist=checklist,
    )
    assert cli["message_type"] == expected["message_type"]
    assert cli["sender"] == "validation"
    assert cli["task_id"] == task_id
    assert cli["payload"] == expected["payload"]
    after = build_pilot_candidates(pilot_governance(), corpus_root=deposited_corpus)
    assert after["in_review"] == status["in_review"]
    assert status["knowledge"].items[item_id]["status"] == "under_review"


def test_pilot_review_decision_cli_refuses_candidate(deposited_corpus):
    governance = pilot_governance()
    status = build_pilot_candidates(governance, corpus_root=deposited_corpus)
    in_review_set = set(status["in_review"])
    candidate = next(
        key for key in status["candidates"] if key not in in_review_set
    )
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "pilot_review_decision.py"),
            "--item-id",
            candidate,
            "--decision",
            "rejeter",
            "--task-id",
            "task-202611250202",
            "--checklist",
            str(CHECKLIST_REJETER),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    assert "fiche hors revue active" in result.stderr