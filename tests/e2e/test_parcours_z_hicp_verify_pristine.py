"""Parcours pilote IPCH — verify --pristine-deposited sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_preflight import preflight_public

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


def test_verify_pristine_deposited_cli_on_corpus(deposited_corpus):
    if preflight_public(deposited_corpus)["review_journal"]["line_count"] != 0:
        pytest.skip("corpus post-E-15 : invariant pristine non applicable")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "verify_hicp_deposited_screen.py"),
            "--pristine-deposited",
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    validate("pilot_screen_verify.v1.json", payload)
    assert payload["screen_digests_aligned"] is True
    assert payload["in_review_count"] == 6
    assert payload["review_journal_line_count"] == 0