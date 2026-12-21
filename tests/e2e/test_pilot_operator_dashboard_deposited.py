"""E2E — pilot_operator_dashboard sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_operator_dashboard.py"
SHELL = REPO_ROOT / "scripts" / "pilot_operator_dashboard.sh"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_operator_dashboard_deposited(deposited_corpus):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    validate("pilot_operator_dashboard.v1.json", payload)
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    assert payload["e15"]["human_blockers_remaining"] is (not post_e15)
    assert payload["e15"]["phase"] == ("clear" if post_e15 else "review_decision")
    assert payload["vague1"]["review_queue_count"] == (0 if post_e15 else 6)
    if post_e15:
        assert payload["review_queue_head"]["aligned"] is False
        assert payload["vague1"]["next_action"]["action"] is None
        assert (
            "kc_publication:worksheets_s52_complete"
            in payload["dashboard_attention"]
        )
        assert payload["vague1"]["corpus_checklists_s52"] == {
            "all_present": True,
            "all_all_true": True,
        }
    else:
        assert payload["review_queue_head"]["aligned"] is True
        assert (
            payload["review_queue_head"]["vague1_canonical_key"]
            == "ck.inflation.biens_hors_energie_label"
        )
    assert "prochaines_actions_humaines" in payload["operator_docs"]
    assert "publication_kc_handoff" in payload["operator_docs"]


def test_operator_dashboard_shell(deposited_corpus):
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    result = subprocess.run(
        ["bash", str(SHELL)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "pilot_operator_dashboard: OK" in result.stdout
    assert "corpus_checklists_s52 present=True" in result.stderr
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    assert f"phase={'clear' if post_e15 else 'review_decision'}" in result.stderr