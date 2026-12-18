"""E2E — prochaine action sur corpus déposé (fiche datée en tête)."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_next_action import next_human_action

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


def test_next_action_is_dated_fiche_on_deposited(deposited_corpus, pre_dated_corpus_only):
    block = next_human_action(deposited_corpus)
    validate("pilot_e15_next_action.v1.json", block)
    assert block["action"]["kind"] == "dated_fiche"
    assert block["action"]["canonical_key"] == DATED_KEY