import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.clock import Clock
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_review_decision_message
from asset_ia.product.pilot_preflight import preflight
from asset_ia.product.pilot_review_journal import (
    append_journal_entry,
    journal_path,
    journal_review_hints,
    read_journal_entries,
)


def test_preflight_marks_replayed_entry_as_historical(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    screens = dict(pilot.SCREEN_DIGESTS)
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    key = "ck.inflation.contribution_to_hicp"
    try:
        pilot.SCREEN_DIGESTS = dict(
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )["review_digests"]
        )
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611251401",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        append_journal_entry(tmp_path, message, recorded_at="2026-11-25T14:01:00Z")
        block = preflight(tmp_path)
        assert key in block["review_journal_hints"]["historical_item_ids"]
        assert block["review_journal_hints"]["stale_item_ids"] == []
        assert key not in block["in_review"]
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_journal_review_hints_detects_stale_packet_hash(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    screens = dict(pilot.SCREEN_DIGESTS)
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    key = "ck.inflation.contribution_to_hicp"
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        entry = {
            "item_id": key,
            "decision": "rejeter",
            "checklist": {name: False for name in CHECKLIST_KEYS},
            "packet_hash": "0" * 64,
            "task_id": "task-202611251402",
            "recorded_at": "2026-11-25T14:02:00Z",
            "actor": "validation",
        }
        journal_path(tmp_path).parent.mkdir(parents=True, exist_ok=True)
        journal_path(tmp_path).write_text(json.dumps(entry) + "\n", encoding="utf-8")
        hints = journal_review_hints(
            read_journal_entries(journal_path(tmp_path)),
            in_review=status["in_review"],
            review_packets=status["review_packets"],
        )
        assert key in hints["stale_item_ids"]
    finally:
        pilot.DIFFERENTIAL = original
        pilot.SCREEN_DIGESTS = screens