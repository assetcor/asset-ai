import json
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.pilot_e15_status import dated_fiche_status, human_blockers_remaining


def test_dated_fiche_status_lists_missing_when_expires_on_null(tmp_path: Path):
    path = tmp_path / "dated_parametre_ipch.json"
    path.write_text(
        json.dumps(
            {
                "canonical_key": DATED_KEY,
                "expires_on": None,
                "source": None,
                "recorded_at": None,
            }
        ),
        encoding="utf-8",
    )
    payload = dated_fiche_status(decision_path=path)
    validate("pilot_e15_status.v1.json", {
        "dated_fiche": payload,
        "review": {
            "in_review_count": 0,
            "journal_line_count": 0,
            "stale_item_ids": [],
            "historical_item_ids": [],
            "under_review_item_ids": [],
        },
        "pristine_deposited": False,
        "screen_digests_aligned": False,
        "publishable": False,
        "strict_preflight_ok": False,
        "human_blockers_remaining": True,
    })
    assert payload["canonical_key"] == DATED_KEY
    assert payload["import_ready"] is False
    assert payload["missing_fields"] == ["expires_on", "source", "recorded_at"]


def test_dated_fiche_status_ready_when_all_fields_set(tmp_path: Path):
    path = tmp_path / "dated_parametre_ipch.json"
    path.write_text(
        json.dumps(
            {
                "canonical_key": DATED_KEY,
                "expires_on": "2026-09-30",
                "source": "Eurostat série déposée",
                "recorded_at": "2026-11-25T09:00:00Z",
            }
        ),
        encoding="utf-8",
    )
    payload = dated_fiche_status(decision_path=path)
    assert payload["import_ready"] is True
    assert payload["missing_fields"] == []