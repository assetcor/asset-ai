import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pytest

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.clock import Clock
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_prepare_decision import (
    prepare_decision_for_item,
    prepare_decision_for_next_action,
    prepare_review_bundle,
)
from asset_ia.product.pilot_review_journal import journal_path


def _minimal_corpus(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    saved = (
        pilot.DIFFERENTIAL,
        pilot.RELEASE_PINS,
        pilot.SNAPSHOT_PINS,
        pilot.DOCUMENT_PINS,
        dict(pilot.SCREEN_DIGESTS),
    )
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    return pilot, saved


def test_prepare_decision_for_review_action(tmp_path: Path):
    pilot, saved = _minimal_corpus(tmp_path)
    try:
        build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        pilot.SCREEN_DIGESTS = {}
        key = "ck.inflation.contribution_to_hicp"
        next_block = next_human_action_from_e15(
            {
                "dated_fiche": {
                    "canonical_key": "ck.x",
                    "import_ready": True,
                    "missing_fields": [],
                },
                "review": {
                    "in_review_count": 1,
                    "journal_line_count": 0,
                    "stale_item_ids": [],
                    "historical_item_ids": [],
                    "under_review_item_ids": [key],
                },
                "human_blockers_remaining": True,
                "pristine_deposited": False,
                "screen_digests_aligned": True,
                "publishable": False,
                "strict_preflight_ok": True,
            }
        )
        checklist = {name: False for name in CHECKLIST_KEYS}
        block = prepare_decision_for_next_action(
            tmp_path,
            next_block,
            decision="rejeter",
            task_id="task-202611251100",
            checklist=checklist,
            verify_journal=True,
        )
        validate("pilot_e15_prepared_decision.v1.json", block)
        validate("knowledge_review_decision.v1.json", block["decision_message"]["payload"])
        assert block["next_action"]["item_id"] == key
        assert block["journal_dry_run_ok"] is True
        assert not journal_path(tmp_path).is_file()
    finally:
        pilot.DIFFERENTIAL = saved[0]
        pilot.RELEASE_PINS = saved[1]
        pilot.SNAPSHOT_PINS = saved[2]
        pilot.DOCUMENT_PINS = saved[3]
        pilot.SCREEN_DIGESTS = saved[4]


def test_prepare_without_verify_journal_omits_dry_run_flag(tmp_path: Path):
    pilot, saved = _minimal_corpus(tmp_path)
    try:
        build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        pilot.SCREEN_DIGESTS = {}
        key = "ck.inflation.contribution_to_hicp"
        next_block = next_human_action_from_e15(
            {
                "dated_fiche": {"canonical_key": "ck.x", "import_ready": True, "missing_fields": []},
                "review": {
                    "in_review_count": 1,
                    "journal_line_count": 0,
                    "stale_item_ids": [],
                    "historical_item_ids": [],
                    "under_review_item_ids": [key],
                },
                "human_blockers_remaining": True,
                "pristine_deposited": False,
                "screen_digests_aligned": True,
                "publishable": False,
                "strict_preflight_ok": True,
            }
        )
        block = prepare_decision_for_next_action(
            tmp_path,
            next_block,
            decision="rejeter",
            task_id="task-202611251100",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        assert "journal_dry_run_ok" not in block
    finally:
        pilot.DIFFERENTIAL = saved[0]
        pilot.RELEASE_PINS = saved[1]
        pilot.SNAPSHOT_PINS = saved[2]
        pilot.DOCUMENT_PINS = saved[3]
        pilot.SCREEN_DIGESTS = saved[4]


def test_prepare_review_bundle_for_pending_reviews(tmp_path: Path, monkeypatch):
    pilot, saved = _minimal_corpus(tmp_path)
    try:
        build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        pilot.SCREEN_DIGESTS = {}
        monkeypatch.setattr(
            "asset_ia.product.dated_parametre.load_dated_parametre_decision",
            lambda **_: {"expires_on": "2026-12-17"},
        )
        checklist = {name: False for name in CHECKLIST_KEYS}
        bundle = prepare_review_bundle(
            tmp_path,
            decision="rejeter",
            task_id_prefix="2026112511",
            checklist=checklist,
            verify_journal=True,
        )
        validate("pilot_e15_review_bundle.v1.json", bundle)
        assert bundle["item_count"] == 1
        assert bundle["items"][0]["task_id"] == "task-202611251101"
        assert bundle["items"][0]["prepared"]["journal_dry_run_ok"] is True
    finally:
        pilot.DIFFERENTIAL = saved[0]
        pilot.RELEASE_PINS = saved[1]
        pilot.SNAPSHOT_PINS = saved[2]
        pilot.DOCUMENT_PINS = saved[3]
        pilot.SCREEN_DIGESTS = saved[4]


def test_prepare_refuses_dated_fiche_next():
    next_block = {
        "action": {
            "kind": "dated_fiche",
            "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
            "missing_fields": ["expires_on"],
        },
        "remaining_count": 1,
        "human_blockers_remaining": True,
    }
    with pytest.raises(AssetError) as error:
        prepare_decision_for_next_action(
            Path("/tmp/unused"),
            next_block,
            decision="rejeter",
            task_id="task-x",
            checklist={k: False for k in CHECKLIST_KEYS},
        )
    assert error.value.code == PRECONDITION_FAILED