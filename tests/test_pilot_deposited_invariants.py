import pytest

from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.pilot_preflight import check_deposited_pilot_invariants


def _minimal_public(**overrides):
    base = {
        "publishable": False,
        "dated_blocked": [
            {
                "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
                "block": "expires_on absent",
            }
        ],
        "in_review": ["ck.inflation.hicp_euro_area"] * 6,
        "review_packets": [{"canonical_key": f"k{i}", "packet_hash": "a" * 64, "aligned_with_screen": True, "status": "under_review", "screen_digest": "a" * 64} for i in range(8)],
        "review_journal": {
            "path": "notes/pilot_review_journal.jsonl",
            "present": False,
            "line_count": 0,
            "entries": [],
        },
        "review_journal_hints": {"stale_item_ids": [], "historical_item_ids": []},
        "screen_digests_aligned": True,
    }
    base.update(overrides)
    return base


def test_check_deposited_invariants_refuses_nonempty_journal():
    public = _minimal_public(
        review_journal={
            "path": "notes/pilot_review_journal.jsonl",
            "present": True,
            "line_count": 1,
            "entries": [],
        }
    )
    with pytest.raises(AssetError) as error:
        check_deposited_pilot_invariants(public)
    assert error.value.code == PRECONDITION_FAILED
    assert "journal non vide" in error.value.cause