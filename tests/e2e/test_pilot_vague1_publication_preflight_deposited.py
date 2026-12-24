"""E2E — pré-vol publication KC sur corpus déposé post-E-15."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_vague1_publication_preflight import (
    VAGUE1_PUBLICATION_SIX_KEYS,
    publication_preflight_payload,
)

from tests.e2e.pilot_deposited_helpers import (
    deposited_kc_six_validated,
    deposited_post_e15_gate_clear,
    product_dated_expires_on,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_vague1_publication_preflight.py"


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_publication_preflight_post_e15_deposited(deposited_corpus):
    if not deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("corpus pas en état post-E-15 gate clear")
    payload = publication_preflight_payload(deposited_corpus)
    validate("pilot_vague1_publication_preflight.v1.json", payload)
    assert payload["e15_phase"] == "clear"
    assert payload["ready_for_kc_publication_review"] is True
    assert payload["blockers"] == []
    assert payload["publishable"] is False
    assert payload["dated_expires_on"] == product_dated_expires_on()
    if deposited_kc_six_validated(deposited_corpus):
        assert payload["kc_validated_count"] == len(VAGUE1_PUBLICATION_SIX_KEYS)
        assert payload["kc_pending_validation_keys"] == []
        for row in payload["six_fiches"]:
            assert row["status"] == "validated"
    else:
        assert payload["kc_validated_count"] == 0
        assert set(payload["kc_pending_validation_keys"]) == set(VAGUE1_PUBLICATION_SIX_KEYS)
    keys = [row["canonical_key"] for row in payload["six_fiches"]]
    assert keys == list(VAGUE1_PUBLICATION_SIX_KEYS)


def test_publication_preflight_cli_exit_zero(deposited_corpus):
    if not deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("corpus pas en état post-E-15 gate clear")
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
    out = json.loads(result.stdout)
    assert out["ready_for_kc_publication_review"] is True