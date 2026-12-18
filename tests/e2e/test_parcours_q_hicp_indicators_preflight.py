"""Parcours pilote IPCH — indicateurs 7.6 pilot_hicp alignés sur preflight_public."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.contracts import validate
from asset_ia.loop import AssetIA
from asset_ia.ops.indicators import collect
from asset_ia.product.hicp_pilot import SCREEN_PATH, pilot_governance
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_progress import e15_progress_from_status
from asset_ia.product.pilot_e15_status import e15_status_from_public
from asset_ia.product.pilot_hicp_checks_bundle import build_pilot_hicp_checks_bundle
from asset_ia.product.pilot_preflight import preflight_public, revue_shared_from_public


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_collect_pilot_hicp_matches_preflight_shared(deposited_corpus):
    public = preflight_public(deposited_corpus)
    shared = revue_shared_from_public(public)
    governance = pilot_governance()
    report = collect(
        AssetIA(library=ResearchLibrary(governance)),
        pilot_corpus_root=str(deposited_corpus),
    )
    know = next(row for row in report["domains"] if row["domain"] == "connaissance")
    pilot = know["pilot_hicp"]
    validate("pilot_hicp_indicators.v1.json", pilot)
    assert pilot["status"] == "ok"
    assert pilot["publishable"] == shared["publishable"]
    assert pilot["in_review_count"] == len(shared["in_review"])
    assert pilot["review_packets"] == shared["review_packets"]
    assert pilot["review_journal"] == shared["review_journal"]
    assert pilot["review_journal_hints"] == shared["review_journal_hints"]
    assert pilot["screen_digests_aligned"] == public["screen_digests_aligned"]
    assert pilot["dated_fiche_blocked"] == bool(public["dated_blocked"])
    validate("pilot_e15_status.v1.json", pilot["e15_status"])
    assert pilot["e15_status"] == e15_status_from_public(public)
    validate("pilot_e15_human_actions.v1.json", pilot["human_actions"])
    assert pilot["human_actions"] == human_actions_from_e15(pilot["e15_status"])
    validate("pilot_e15_next_action.v1.json", pilot["next_action"])
    assert pilot["next_action"] == next_human_action_from_e15(pilot["e15_status"])
    validate("pilot_e15_progress.v1.json", pilot["e15_progress"])
    assert pilot["e15_progress"] == e15_progress_from_status(pilot["e15_status"])
    built = build_pilot_hicp_checks_bundle(deposited_corpus)
    assert pilot["e15_status"] == built["e15_status"]
    assert pilot["human_actions"] == built["human_actions"]
    assert pilot["e15_progress"] == built["e15_progress"]
    assert pilot["next_action"] == built["next_action"]