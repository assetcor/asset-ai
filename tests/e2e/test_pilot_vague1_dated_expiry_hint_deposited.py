"""E2E — pilot_vague1_dated_expiry_hint.py sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import product_dated_expires_on

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_dated_expiry_hint.py"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_dated_expiry_hint_on_deposited_corpus(deposited_corpus):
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
    validate("pilot_vague1_dated_expiry_hint.v1.json", payload)
    assert payload["dated_import_ready"] is True
    assert payload["expires_on"] == product_dated_expires_on()
    assert payload["severity"] in ("alert", "ok", "past_due")
    if payload.get("days_until_expires_on", 99) <= 3:
        assert payload["severity"] == "alert"