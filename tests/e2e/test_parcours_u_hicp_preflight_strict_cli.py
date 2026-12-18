"""Parcours pilote IPCH — preflight --strict CLI sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_DIGESTS, SCREEN_PATH

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear
from asset_ia.product.pilot_preflight import preflight_public, strict_preflight_issues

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


def test_preflight_strict_cli_succeeds_on_clean_deposited_corpus(deposited_corpus):
    expected = preflight_public(deposited_corpus)
    assert strict_preflight_issues(expected) is None
    assert expected["review_journal_hints"]["stale_item_ids"] == []
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_review_preflight.py"), "--strict"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    validate("pilot_preflight_public.v1.json", cli)
    assert cli == expected
    assert cli["screen_digests_aligned"] is True
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    assert len(cli["in_review"]) == (
        0 if post_e15 else PILOT_DEPOSITED_IN_REVIEW_COUNT
    )
    if not post_e15:
        for row in cli["review_packets"]:
            screen = SCREEN_DIGESTS.get(row["canonical_key"])
            if screen is not None:
                assert row["packet_hash"] == screen