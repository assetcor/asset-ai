from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase_from_snapshot


def test_playbook_phase_clear_when_no_blockers():
    snapshot = {
        "dated_fiche_product": {"import_ready": True, "missing_fields": []},
        "corpus": {
            "e15_status": {"human_blockers_remaining": False},
            "next_action": {
                "action": None,
                "remaining_count": 0,
                "human_blockers_remaining": False,
            },
        },
    }
    block = e15_playbook_phase_from_snapshot(snapshot)
    validate("pilot_e15_playbook_phase.v1.json", block)
    assert block["phase"] == "clear"
    assert block["playbook_doc"].endswith("pilot-e15-apres-saisie-datee.md")


def test_playbook_phase_equals_next_action_kind_when_blocked():
    for kind in ("dated_fiche", "review_decision", "journal_stale"):
        snapshot = {
            "dated_fiche_product": {"import_ready": False, "missing_fields": ["expires_on"]},
            "corpus": {
                "e15_status": {"human_blockers_remaining": True},
                "next_action": {
                    "action": {"kind": kind, "item_id": "ck.x"} if kind != "dated_fiche" else {"kind": kind},
                    "remaining_count": 1,
                    "human_blockers_remaining": True,
                },
            },
        }
        if kind == "dated_fiche":
            snapshot["corpus"]["next_action"]["action"] = {
                "kind": "dated_fiche",
                "canonical_key": "ck.x",
                "missing_fields": ["expires_on"],
            }
        block = e15_playbook_phase_from_snapshot(snapshot)
        assert block["phase"] == kind


def test_playbook_phase_dated_before_import_ready():
    snapshot = {
        "dated_fiche_product": {"import_ready": False, "missing_fields": ["expires_on"]},
        "corpus": {
            "e15_status": {"human_blockers_remaining": True},
            "next_action": {
                "action": {
                    "kind": "dated_fiche",
                    "canonical_key": "ck.x",
                    "missing_fields": ["expires_on"],
                },
                "remaining_count": 1,
                "human_blockers_remaining": True,
            },
        },
    }
    block = e15_playbook_phase_from_snapshot(snapshot)
    assert block["phase"] == "dated_fiche"
    assert block["playbook_doc"].endswith("pilot-ipch-operateur-e15.md")