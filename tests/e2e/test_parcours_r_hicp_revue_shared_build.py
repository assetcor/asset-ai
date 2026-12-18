"""Parcours pilote IPCH — revue_shared build vs preflight_public sur corpus déposé."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH, build_pilot_candidates, pilot_governance
from asset_ia.product.pilot_preflight import (
    preflight_public,
    revue_shared_from_build,
    revue_shared_from_public,
)

def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_revue_shared_from_build_matches_preflight_public(deposited_corpus):
    governance = pilot_governance()
    status = build_pilot_candidates(governance, corpus_root=deposited_corpus)
    from_build = revue_shared_from_build(status, deposited_corpus)
    from_public = revue_shared_from_public(preflight_public(deposited_corpus))
    assert from_build == from_public