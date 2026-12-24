"""Parcours pilote IPCH — rebuild, tick surveillance, empreintes déposées."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.contracts import validate
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.product.hicp_pilot import (
    DATED_KEY,
    SCREEN_DIGESTS,
    SCREEN_PATH,
    pilot_collected_at,
    pilot_governance,
)
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready
from asset_ia.product.pilot_preflight import preflight_public

from tests.e2e.pilot_deposited_helpers import (
    PILOT_POST_E15_JOURNAL_LINES,
    assert_review_packets_screen_alignment,
    deposited_kc_six_validated,
    deposited_post_e15_gate_clear,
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


def test_orchestrator_hicp_surveillance_matches_deposited_screen_digests(deposited_corpus):
    governance = pilot_governance()
    library = ResearchLibrary(governance)
    system = AssetIA(library=library)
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
    payload = reply["payload"]
    validate("orchestrator_task_status.v1.json", payload)
    assert payload["decision"] == "pilot_surveillance"
    assert payload["coverage"]["publishable"] is False
    assert preflight_public(deposited_corpus)["screen_digests_aligned"] is True
    assert len(payload["coverage"]["review_digests"]) == len(SCREEN_DIGESTS)
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    assert len(payload["coverage"]["in_review"]) == (0 if post_e15 else 6)
    packets = payload["coverage"]["review_packets"]
    assert len(packets) == len(SCREEN_DIGESTS)
    if post_e15:
        assert preflight_public(deposited_corpus)["screen_digests_aligned"] is True
        if deposited_kc_six_validated(deposited_corpus):
            assert_review_packets_screen_alignment(packets)
    else:
        assert all(row["aligned_with_screen"] for row in packets)
    validate("knowledge_snapshot.v1.json", payload["coverage"]["knowledge_snapshot"])
    assert DATED_KEY not in payload["coverage"]["in_review"]
    journal = payload["coverage"]["review_journal"]
    hints = payload["coverage"]["review_journal_hints"]
    if post_e15:
        assert journal["line_count"] == PILOT_POST_E15_JOURNAL_LINES
        assert len(journal["entries"]) == PILOT_POST_E15_JOURNAL_LINES
        assert hints["stale_item_ids"] == []
        assert len(hints["historical_item_ids"]) == 6
    else:
        assert journal["line_count"] == 0
        assert journal["entries"] == []
        assert hints["stale_item_ids"] == []
        assert hints["historical_item_ids"] == []
    dated_ready = dated_fiche_parcours_ready()
    if dated_ready:
        assert not any("expires_on absent" in warning for warning in payload["warnings"])
    else:
        assert any("expires_on absent" in warning for warning in payload["warnings"])
    validate("pilot_e15_status.v1.json", payload["coverage"]["e15_status"])
    blockers = payload["coverage"]["e15_status"]["human_blockers_remaining"]
    assert blockers is (not post_e15)
    validate("pilot_e15_human_actions.v1.json", payload["coverage"]["human_actions"])
    validate("pilot_e15_next_action.v1.json", payload["coverage"]["next_action"])
    next_action = payload["coverage"]["next_action"]["action"]
    if post_e15:
        assert next_action is None
    else:
        kind = next_action["kind"]
        assert kind == ("review_decision" if dated_ready else "dated_fiche")
    validate("pilot_e15_progress.v1.json", payload["coverage"]["e15_progress"])
    assert payload["coverage"]["e15_progress"]["human_blockers_remaining"] is (
        not post_e15
    )
    assert reply["task_id"].startswith("task-")