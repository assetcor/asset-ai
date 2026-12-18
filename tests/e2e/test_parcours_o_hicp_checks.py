"""Parcours pilote IPCH — pilot_hicp_checks.sh sur corpus déposé."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_PATH
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready
from asset_ia.product.pilot_hicp_checks_bundle import parse_pilot_hicp_checks_stdout

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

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


def test_pilot_hicp_checks_on_deposited_corpus(deposited_corpus):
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
    e15 = blocks["e15_status"]
    human = blocks["human_actions"]
    progress = blocks["e15_progress"]
    next_action = blocks["next_action"]
    dated_ready = dated_fiche_parcours_ready()
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert next_action["action"] is None
    else:
        assert next_action["action"]["kind"] == (
            "review_decision" if dated_ready else "dated_fiche"
        )
    validate("pilot_screen_verify.v1.json", verify)
    assert verify["screen_digests_aligned"] is True
    assert verify["in_review_count"] == (0 if post_e15 else PILOT_DEPOSITED_IN_REVIEW_COUNT)
    validate("pilot_e15_human_actions.v1.json", human)
    assert len(human["actions"]) == (
        0
        if post_e15
        else (
            PILOT_DEPOSITED_IN_REVIEW_COUNT
            if dated_ready
            else 1 + PILOT_DEPOSITED_IN_REVIEW_COUNT
        )
    )
    assert human["human_blockers_remaining"] is e15["human_blockers_remaining"]
    validate("pilot_e15_progress.v1.json", progress)
    assert progress["human_actions_count"] == len(human["actions"])