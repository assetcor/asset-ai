from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.pilot_e15_human_actions import (
    human_actions_from_e15,
    human_actions_from_public,
)
from asset_ia.product.pilot_e15_status import e15_status_from_public


def test_human_actions_lists_dated_and_review_from_status():
    status = {
        "dated_fiche": {
            "canonical_key": DATED_KEY,
            "import_ready": False,
            "missing_fields": ["expires_on", "source", "recorded_at"],
        },
        "review": {
            "in_review_count": 2,
            "journal_line_count": 0,
            "stale_item_ids": ["ck.stale"],
            "historical_item_ids": [],
            "under_review_item_ids": ["ck.a", "ck.b"],
        },
        "human_blockers_remaining": True,
        "pristine_deposited": False,
        "screen_digests_aligned": True,
        "publishable": False,
        "strict_preflight_ok": True,
    }
    block = human_actions_from_e15(status)
    validate("pilot_e15_human_actions.v1.json", block)
    assert block["human_blockers_remaining"] is True
    kinds = [row["kind"] for row in block["actions"]]
    assert kinds == ["dated_fiche", "review_decision", "review_decision", "journal_stale"]
    assert block["actions"][0]["missing_fields"] == ["expires_on", "source", "recorded_at"]


def test_human_actions_from_public_matches_chained(tmp_path: Path):
    public = {
        "in_review": [],
        "review_journal": {"line_count": 0},
        "review_journal_hints": {"stale_item_ids": [], "historical_item_ids": []},
        "screen_digests_aligned": True,
        "publishable": False,
        "dated_blocked": [],
    }
    status = e15_status_from_public(public)
    assert human_actions_from_public(public) == human_actions_from_e15(status)