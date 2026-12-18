from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.pilot_e15_derived import e15_derived_from_status, e15_surfaces_from_public
from asset_ia.product.pilot_e15_status import e15_status_from_public
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_progress import e15_progress_from_status


def _sample_status() -> dict:
    return {
        "dated_fiche": {
            "canonical_key": DATED_KEY,
            "import_ready": False,
            "missing_fields": ["expires_on"],
        },
        "review": {
            "in_review_count": 2,
            "journal_line_count": 0,
            "stale_item_ids": [],
            "historical_item_ids": [],
            "under_review_item_ids": ["ck.a", "ck.b"],
        },
        "human_blockers_remaining": True,
        "pristine_deposited": True,
        "screen_digests_aligned": True,
        "publishable": False,
        "strict_preflight_ok": True,
    }


def test_e15_derived_matches_individual_builders():
    status = _sample_status()
    block = e15_derived_from_status(status)
    assert block["human_actions"] == human_actions_from_e15(status)
    assert block["e15_progress"] == e15_progress_from_status(status)
    assert block["next_action"] == next_human_action_from_e15(status)
    validate("pilot_e15_human_actions.v1.json", block["human_actions"])
    validate("pilot_e15_progress.v1.json", block["e15_progress"])
    validate("pilot_e15_next_action.v1.json", block["next_action"])


def test_e15_surfaces_from_public_matches_status_plus_derived():
    public = {
        "in_review": ["ck.a"],
        "review_journal": {"line_count": 0},
        "review_journal_hints": {"stale_item_ids": [], "historical_item_ids": []},
        "screen_digests_aligned": True,
        "publishable": False,
    }
    surfaces = e15_surfaces_from_public(public)
    status = e15_status_from_public(public)
    derived = e15_derived_from_status(status)
    assert surfaces == {"e15_status": status, **derived}