"""E2E — empreintes journal E-15 pour publication KC."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_DIGESTS, SCREEN_PATH
from asset_ia.product.pilot_vague1_publication_packets import publication_packet_index_payload

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_publication_packet_index_matches_screen_deposited(deposited_corpus):
    if not deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("corpus pas en état post-E-15 gate clear")
    payload = publication_packet_index_payload(deposited_corpus)
    validate("pilot_vague1_publication_packet_index.v1.json", payload)
    assert payload["complete"] is True
    for row in payload["six_fiches"]:
        key = row["canonical_key"]
        journal_hash = row["e15_journal_packet_hash"]
        assert journal_hash
        assert SCREEN_DIGESTS[key] == journal_hash