"""Parcours pilote IPCH — sorties JSON contractuelles de pilot_hicp_checks.sh."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_PATH
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_progress import e15_progress_from_status
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready
from asset_ia.product.pilot_hicp_checks_bundle import parse_pilot_hicp_checks_stdout

from tests.e2e.pilot_deposited_helpers import (
    PILOT_POST_E15_JOURNAL_LINES,
    deposited_post_e15_gate_clear,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_pilot_hicp_checks_stdout_matches_pilot_contracts(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    blocks = parse_pilot_hicp_checks_stdout(result.stdout)
    verify = blocks["verify"]
    preflight = blocks["preflight"]
    e15 = blocks["e15_status"]
    human = blocks["human_actions"]
    progress = blocks["e15_progress"]
    next_action = blocks["next_action"]
    assert verify["screen_digests_aligned"] is True
    assert preflight["screen_digests_aligned"] is True
    assert e15["dated_fiche"]["import_ready"] is dated_fiche_parcours_ready()
    assert e15["strict_preflight_ok"] is True
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert e15["pristine_deposited"] is False
        assert e15["review"]["journal_line_count"] == PILOT_POST_E15_JOURNAL_LINES
        assert e15["review"]["in_review_count"] == len(preflight["in_review"]) == 0
        assert e15["human_blockers_remaining"] is False
    else:
        assert e15["pristine_deposited"] is True
        assert e15["review"]["in_review_count"] == len(preflight["in_review"]) == (
            PILOT_DEPOSITED_IN_REVIEW_COUNT
        )
        assert e15["review"]["under_review_item_ids"] == preflight["in_review"]
        assert e15["human_blockers_remaining"] is True
    assert e15["review"]["under_review_item_ids"] == preflight["in_review"]
    assert human == human_actions_from_e15(e15)
    validate("pilot_e15_progress.v1.json", progress)
    assert progress == e15_progress_from_status(e15)
    validate("pilot_e15_next_action.v1.json", next_action)
    assert next_action == next_human_action_from_e15(e15)