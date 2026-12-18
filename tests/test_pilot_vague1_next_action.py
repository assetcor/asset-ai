"""Prochaine action vague 1 depuis priorités synthétiques."""

from asset_ia.product.pilot_vague1_next_action import (
    default_checklist_fixture,
    vague1_next_action_from_priorities,
)


def test_next_action_first_in_queue():
    priorities = {
        "review_queue": [
            {
                "order": 1,
                "canonical_key": "ck.inflation.biens_hors_energie_label",
                "kc06_ready": True,
            }
        ],
        "sd_transcription_gap_count": 2,
    }
    payload = vague1_next_action_from_priorities(priorities)
    assert payload["review_queue_remaining"] == 1
    assert payload["sd_decision_pending"] is True
    assert payload["action"]["review_guide_doc"].endswith("vague1-revue-regles.md")
    assert payload["action"]["checklist_fixture"].endswith(
        "pilot_checklist_complements_generic_worksheet.json"
    )


def test_default_checklist_fixtures():
    assert default_checklist_fixture("ck.inflation.hicp_euro_area").endswith(
        "definition_worksheet.json"
    )
    assert default_checklist_fixture(
        "ck.inflation.contribution_to_hicp"
    ).endswith("contribution_worksheet.json")


def test_next_action_empty_queue():
    payload = vague1_next_action_from_priorities(
        {"review_queue": [], "sd_transcription_gap_count": 0}
    )
    assert payload["action"] is None
    assert payload["sd_adr_doc"] is None