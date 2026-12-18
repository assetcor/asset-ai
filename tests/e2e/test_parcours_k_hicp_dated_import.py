"""Parcours pilote IPCH — fiche datée importée quand expires_on est renseigné."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.hicp_pilot import SCREEN_PATH, build_pilot_candidates, pilot_governance
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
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


@pytest.mark.use_product_dated_decision
@pytest.mark.skipif(
    not dated_fiche_parcours_ready(),
    reason=DATED_FICHE_PARCOURS_SKIP_REASON,
)
def test_deposited_corpus_imports_dated_fiche_with_kc06(deposited_corpus):
    status = build_pilot_candidates(pilot_governance(), corpus_root=deposited_corpus)
    assert DATED_KEY in status["knowledge"].items
    assert status["knowledge"].items[DATED_KEY]["status"] == "candidate"
    assert not any(row["canonical_key"] == DATED_KEY for row in status["blocked"])
    dated_row = next(
        row for row in status["coverage"] if row["canonical_key"] == DATED_KEY
    )
    assert dated_row["kc06_ready"] is True
    assert status["publishable"] is False