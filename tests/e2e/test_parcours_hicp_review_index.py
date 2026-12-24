"""Parcours pilote IPCH — script index revue aligné sur le corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import (
    PILOT_DEPOSITED_IN_REVIEW_COUNT,
    SCREEN_DIGESTS,
    SCREEN_PATH,
    build_pilot_candidates,
    pilot_governance,
)

from tests.e2e.pilot_deposited_helpers import (
    assert_review_packets_screen_alignment,
    deposited_kc_six_validated,
    deposited_post_e15_gate_clear,
)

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


def test_pilot_review_index_cli_matches_rebuild(deposited_corpus):
    status = build_pilot_candidates(pilot_governance(), corpus_root=deposited_corpus)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_review_index.py")],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    validate("pilot_review_index.v1.json", cli)
    assert cli["in_review"] == status["in_review"]
    assert cli["review_packets"] == status["review_packets"]
    assert cli["publishable"] == status["publishable"]
    assert cli["dated_blocked"] == status["blocked"]
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    kc_done = deposited_kc_six_validated(deposited_corpus)
    assert len(cli["in_review"]) == (0 if post_e15 else PILOT_DEPOSITED_IN_REVIEW_COUNT)
    assert len(cli["review_packets"]) == len(SCREEN_DIGESTS)
    if not post_e15:
        assert all(row["aligned_with_screen"] for row in cli["review_packets"])
        for key, expected in SCREEN_DIGESTS.items():
            row = next(r for r in cli["review_packets"] if r["canonical_key"] == key)
            assert row["screen_digest"] == expected
    elif kc_done:
        assert_review_packets_screen_alignment(cli["review_packets"])