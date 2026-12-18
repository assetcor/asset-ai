"""Parcours pilote IPCH — coverage orchestrateur alignée sur preflight_public."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.contracts import validate
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.product.hicp_pilot import SCREEN_PATH, pilot_collected_at, pilot_governance
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_progress import e15_progress
from asset_ia.product.pilot_e15_status import e15_status
from asset_ia.product.pilot_hicp_checks_bundle import build_pilot_hicp_checks_bundle
from asset_ia.product.pilot_preflight import preflight_public, revue_shared_from_public

REVIEW_KEYS = (
    "publishable",
    "in_review",
    "review_packets",
    "review_journal",
    "review_journal_hints",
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


def test_orchestrator_revue_coverage_matches_preflight(deposited_corpus):
    public = preflight_public(deposited_corpus)
    expected = revue_shared_from_public(public)
    governance = pilot_governance()
    system = AssetIA(library=ResearchLibrary(governance))
    now = governance.clock.now()
    collected = pilot_collected_at().strftime("%Y-%m-%dT%H:%M:%SZ")
    reply = system.handle(
        build_message(
            message_type="orchestrator.task.create",
            message_id=new_object_id("msg-", now=now),
            task_id=new_object_id("task-", now=now),
            sent_at=collected,
            sender="interface",
            payload={
                "mode": "automatique",
                "pilot_task": "hicp_surveillance",
                "corpus_root": str(deposited_corpus),
            },
        )
    )
    coverage = reply["payload"]["coverage"]
    slice_ = {key: coverage[key] for key in REVIEW_KEYS}
    validate("pilot_revue_shared.v1.json", slice_)
    assert slice_ == expected
    assert public["screen_digests_aligned"] is True
    validate("pilot_e15_status.v1.json", coverage["e15_status"])
    assert coverage["e15_status"] == e15_status(deposited_corpus)
    assert (
        coverage["e15_status"]["human_blockers_remaining"]
        == e15_status(deposited_corpus)["human_blockers_remaining"]
    )
    validate("pilot_e15_human_actions.v1.json", coverage["human_actions"])
    assert coverage["human_actions"] == human_actions_from_e15(coverage["e15_status"])
    validate("pilot_e15_next_action.v1.json", coverage["next_action"])
    assert coverage["next_action"] == next_human_action_from_e15(coverage["e15_status"])
    validate("pilot_e15_progress.v1.json", coverage["e15_progress"])
    assert coverage["e15_progress"] == e15_progress(deposited_corpus)
    built = build_pilot_hicp_checks_bundle(deposited_corpus)
    assert coverage["e15_status"] == built["e15_status"]
    assert coverage["human_actions"] == built["human_actions"]
    assert coverage["e15_progress"] == built["e15_progress"]
    assert coverage["next_action"] == built["next_action"]