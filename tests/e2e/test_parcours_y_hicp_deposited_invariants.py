"""Parcours pilote IPCH — invariants du corpus déposé (journal vide)."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import DATED_KEY, PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_DIGESTS, SCREEN_PATH
from asset_ia.product.pilot_preflight import check_deposited_pilot_invariants, preflight_public

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_deposited_corpus_matches_pilot_invariants(deposited_corpus):
    if deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("corpus post-E-15 : invariants pristine non applicables")
    public = preflight_public(deposited_corpus)
    check_deposited_pilot_invariants(public)
    assert len(SCREEN_DIGESTS) == len(public["review_packets"])
    assert len(public["in_review"]) == PILOT_DEPOSITED_IN_REVIEW_COUNT
    assert DATED_KEY not in public["in_review"]