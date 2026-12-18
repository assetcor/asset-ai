"""E2E — phase playbook sur dépôt courant (dated_fiche attendu)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_playbook_phase.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_playbook_phase_is_dated_fiche_on_deposited(deposited_corpus, pre_dated_corpus_only):
    block = e15_playbook_phase(deposited_corpus)
    validate("pilot_e15_playbook_phase.v1.json", block)
    assert block["phase"] == "dated_fiche"
    assert block["dated_fiche_import_ready"] is False
    assert block["human_blockers_remaining"] is True
    assert "dated_parametre_ipch" in block["operator_hint"]


def test_playbook_phase_cli(deposited_corpus):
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
    dated_ready = dated_fiche_parcours_ready()
    if deposited_post_e15_gate_clear(deposited_corpus):
        assert payload["phase"] == "clear"
    else:
        assert payload["phase"] == ("review_decision" if dated_ready else "dated_fiche")