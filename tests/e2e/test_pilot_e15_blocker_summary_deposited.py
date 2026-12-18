"""E2E — blocker summary avec corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_blocker_summary import e15_blocker_summary
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_blocker_summary.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_blocker_summary_with_deposited_corpus(deposited_corpus):
    payload = e15_blocker_summary(deposited_corpus)
    validate("pilot_e15_blocker_summary.v1.json", payload)
    assert payload["corpus"] is not None
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    assert payload["corpus"]["human_blockers_remaining"] is (not post_e15)
    if post_e15:
        assert payload["corpus"]["playbook_phase"] == "clear"
    else:
        phase = "review_decision" if dated_fiche_parcours_ready() else "dated_fiche"
        assert payload["corpus"]["playbook_phase"] == phase
    if not dated_fiche_parcours_ready():
        assert "dated_parametre_ipch" in payload["corpus"]["operator_hint"]


def test_blocker_summary_cli(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    validate("pilot_e15_blocker_summary.v1.json", payload)
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert payload["corpus"]["playbook_phase"] == "clear"
    else:
        phase = "review_decision" if dated_fiche_parcours_ready() else "dated_fiche"
        assert payload["corpus"]["playbook_phase"] == phase