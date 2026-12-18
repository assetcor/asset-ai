"""Parcours pilote IPCH — script état du journal aligné sur journal_summary."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_review_journal import journal_summary

REPO_ROOT = Path(__file__).resolve().parents[2]


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_pilot_review_journal_status_cli_matches_summary(deposited_corpus):
    expected = journal_summary(deposited_corpus)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_review_journal_status.py")],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    validate("pilot_review_journal_summary.v1.json", cli)
    assert cli == expected