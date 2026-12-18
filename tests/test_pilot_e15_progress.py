from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_progress import e15_gate_blocker_from_status, e15_progress_from_status


def test_e15_progress_from_deposited_like_status():
    status = {
        "dated_fiche": {
            "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
            "import_ready": False,
            "missing_fields": ["expires_on", "source", "recorded_at"],
        },
        "review": {
            "in_review_count": 6,
            "journal_line_count": 0,
            "stale_item_ids": [],
            "historical_item_ids": [],
            "under_review_item_ids": [f"ck.item{i}" for i in range(6)],
        },
        "human_blockers_remaining": True,
        "pristine_deposited": True,
        "screen_digests_aligned": True,
        "publishable": False,
        "strict_preflight_ok": True,
    }
    block = e15_progress_from_status(status)
    validate("pilot_e15_progress.v1.json", block)
    assert block["dated_fiche_import_ready"] is False
    assert block["review_decisions_pending"] == 6
    assert block["human_actions_count"] == 7
    assert block["human_blockers_remaining"] is True


def test_e15_gate_blocker_pairs_progress_and_next_action():
    status = {
        "dated_fiche": {
            "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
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
        "pristine_deposited": True,
        "screen_digests_aligned": True,
        "publishable": False,
        "strict_preflight_ok": True,
    }
    hint = e15_gate_blocker_from_status(status)
    validate("pilot_e15_gate_blocker.v1.json", hint)
    assert hint["next_action"]["action"]["kind"] == "dated_fiche"
    assert hint["progress"]["human_actions_count"] == 2