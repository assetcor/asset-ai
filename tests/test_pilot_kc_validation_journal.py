import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pytest

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.clock import Clock
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates
from asset_ia.product.pilot_kc_validation_journal import entry_from_message


def test_kc_validation_entry_schema_requires_valider_and_full_checklist():
    checklist = {name: True for name in CHECKLIST_KEYS}
    message = {
        "message_type": "knowledge.review.decision",
        "message_id": "msg-test",
        "task_id": "task-202611251001",
        "sent_at": "2026-11-25T10:00:00Z",
        "sender": "validation",
        "payload": {
            "item_id": "ck.inflation.cutoff_september_2026",
            "decision": "valider",
            "checklist": checklist,
            "packet_hash": "a" * 64,
        },
        "schema_version": "1",
    }
    entry = entry_from_message(message, recorded_at="2026-11-25T10:00:01Z")
    validate("pilot_kc_validation_journal_entry.v1.json", entry)
    assert entry["decision"] == "valider"


def test_kc_validation_entry_refuses_incomplete_checklist():
    message = {
        "message_type": "knowledge.review.decision",
        "message_id": "msg-test",
        "task_id": "task-202611251001",
        "sent_at": "2026-11-25T10:00:00Z",
        "sender": "validation",
        "payload": {
            "item_id": "ck.inflation.cutoff_september_2026",
            "decision": "valider",
            "checklist": {name: False for name in CHECKLIST_KEYS},
            "packet_hash": "a" * 64,
        },
        "schema_version": "1",
    }
    with pytest.raises(AssetError) as error:
        entry_from_message(message, recorded_at="2026-11-25T10:00:01Z")
    assert error.value.code == PRECONDITION_FAILED


def test_build_without_kc_validation_journal_unchanged(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    pilot.SCREEN_DIGESTS = {}
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert status["fiches_validated"] == []
    finally:
        pilot.DIFFERENTIAL = original