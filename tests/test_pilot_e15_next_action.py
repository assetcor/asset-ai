from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15


def test_next_action_prefers_dated_fiche():
    status = {
        "dated_fiche": {
            "canonical_key": DATED_KEY,
            "import_ready": False,
            "missing_fields": ["expires_on"],
        },
        "review": {
            "in_review_count": 1,
            "journal_line_count": 0,
            "stale_item_ids": [],
            "historical_item_ids": [],
            "under_review_item_ids": ["ck.a"],
        },
        "human_blockers_remaining": True,
        "pristine_deposited": False,
        "screen_digests_aligned": True,
        "publishable": False,
        "strict_preflight_ok": True,
    }
    block = next_human_action_from_e15(status)
    validate("pilot_e15_next_action.v1.json", block)
    assert block["action"]["kind"] == "dated_fiche"
    assert block["remaining_count"] == 2


def test_next_action_none_when_clear():
    status = {
        "dated_fiche": {
            "canonical_key": DATED_KEY,
            "import_ready": True,
            "missing_fields": [],
        },
        "review": {
            "in_review_count": 0,
            "journal_line_count": 0,
            "stale_item_ids": [],
            "historical_item_ids": [],
            "under_review_item_ids": [],
        },
        "human_blockers_remaining": False,
        "pristine_deposited": False,
        "screen_digests_aligned": True,
        "publishable": False,
        "strict_preflight_ok": True,
    }
    block = next_human_action_from_e15(status)
    assert block["action"] is None
    assert block["remaining_count"] == 0