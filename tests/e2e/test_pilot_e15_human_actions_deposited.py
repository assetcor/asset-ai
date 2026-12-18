"""E2E — actions humaines sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.hicp_pilot import PILOT_DEPOSITED_IN_REVIEW_COUNT, SCREEN_PATH
from asset_ia.product.pilot_e15_human_actions import human_actions
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready
from asset_ia.product.pilot_preflight import preflight_public

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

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


def test_human_actions_on_deposited_corpus(deposited_corpus):
    public = preflight_public(deposited_corpus)
    block = human_actions(deposited_corpus)
    validate("pilot_e15_human_actions.v1.json", block)
    dated_ready = dated_fiche_parcours_ready()
    dated = [a for a in block["actions"] if a["kind"] == "dated_fiche"]
    reviews = [a for a in block["actions"] if a["kind"] == "review_decision"]
    stale = [a for a in block["actions"] if a["kind"] == "journal_stale"]
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert block["human_blockers_remaining"] is False
        assert dated == []
        assert reviews == []
        assert stale == []
    else:
        assert block["human_blockers_remaining"] is True
        if dated_ready:
            assert dated == []
            assert len(reviews) == PILOT_DEPOSITED_IN_REVIEW_COUNT
        else:
            assert len(dated) == 1
            assert dated[0]["canonical_key"] == DATED_KEY
            assert dated[0]["missing_fields"] == ["expires_on", "source", "recorded_at"]
            assert len(reviews) == PILOT_DEPOSITED_IN_REVIEW_COUNT
        assert {row["item_id"] for row in reviews} == set(public["in_review"])
        assert stale == []

    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_e15_human_actions.py")],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == block