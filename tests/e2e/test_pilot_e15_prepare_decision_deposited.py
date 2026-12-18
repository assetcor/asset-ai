"""E2E — prepare bloqué tant que la prochaine action est la fiche datée."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_prepare_decision.py"
CHECKLIST = REPO_ROOT / "tests/fixtures/pilot_checklist_rejeter.json"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_prepare_decision_refuses_until_dated_fiche_done(deposited_corpus, pre_dated_corpus_only):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "--decision",
            "rejeter",
            "--task-id",
            "task-202611251200",
            "--checklist",
            str(CHECKLIST),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    assert "fiche datée" in result.stderr
    assert "operator_hint:" in result.stderr
    assert "dated_parametre_ipch" in result.stderr