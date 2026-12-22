import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_review_decision_message
from asset_ia.product.pilot_review_journal import (
    append_journal_entry,
    entry_from_message,
    journal_path,
    read_journal_entries,
    replay_pilot_review_journal,
    verify_message_against_pilot_index,
)


def _pilot_fixture(tmp_path: Path):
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
    return pilot, original, pins, snapshots, documents, screens


def test_replay_journal_rejeter_leaves_fewer_under_review(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        key = "ck.inflation.contribution_to_hicp"
        before = sum(
            1
            for row in status["knowledge"].items.values()
            if row["status"] == "under_review"
        )
        pilot.SCREEN_DIGESTS = {}
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250905",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        append_journal_entry(
            tmp_path,
            message,
            recorded_at="2026-11-25T09:05:00Z",
        )
        pilot.SCREEN_DIGESTS = {}
        replay_pilot_review_journal(status["knowledge"], journal_path(tmp_path))
        assert status["knowledge"].items[key]["status"] == "rejected"
        after = sum(
            1
            for row in status["knowledge"].items.values()
            if row["status"] == "under_review"
        )
        assert after == before - 1
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_build_syncs_coverage_status_after_journal_replay(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = dict(status["review_digests"])
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250906",
            canonical_key=key,
            decision="complements",
            checklist={name: True for name in CHECKLIST_KEYS},
        )
        append_journal_entry(
            tmp_path,
            message,
            recorded_at="2026-11-25T09:06:00Z",
        )
        rebuilt = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert rebuilt["knowledge"].items[key]["status"] == "candidate"
        row = next(r for r in rebuilt["coverage"] if r["canonical_key"] == key)
        assert row["status"] == "candidate"
        assert key not in rebuilt["in_review"]
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_build_replays_journal_on_second_rebuild(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = dict(status["review_digests"])
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250907",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        append_journal_entry(
            tmp_path,
            message,
            recorded_at="2026-11-25T09:07:00Z",
        )
        again = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert again["knowledge"].items[key]["status"] == "rejected"
        assert key not in again["in_review"]
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_append_refuses_message_not_aligned_with_index(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250908",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        message["payload"]["packet_hash"] = "0" * 64
        with pytest.raises(AssetError) as error:
            append_journal_entry(
                tmp_path,
                message,
                recorded_at="2026-11-25T09:08:00Z",
            )
        assert error.value.code == PRECONDITION_FAILED
        assert not journal_path(tmp_path).is_file()
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_verify_message_against_pilot_index_matches_review_packets(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = {}
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250909",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        row = verify_message_against_pilot_index(tmp_path, message)
        assert row["canonical_key"] == key
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_from_corpus_refuses_valider(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        build_pilot_candidates(governance, corpus_root=tmp_path)
        from asset_ia.product.hicp_pilot import pilot_review_decision_from_corpus

        with pytest.raises(AssetError) as error:
            pilot_review_decision_from_corpus(
                tmp_path,
                item_id="ck.inflation.contribution_to_hicp",
                decision="valider",
                task_id="task-202611251301",
                checklist={name: True for name in CHECKLIST_KEYS},
            )
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_append_refuses_valider_in_pilot_perimeter(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = {}
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250910",
            canonical_key=key,
            decision="valider",
            checklist={name: True for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        with pytest.raises(AssetError) as error:
            append_journal_entry(
                tmp_path,
                message,
                recorded_at="2026-11-25T09:10:00Z",
            )
        assert error.value.code == PRECONDITION_FAILED
        assert not journal_path(tmp_path).is_file()
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_append_refuses_duplicate_packet_hash(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = {}
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250911",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        append_journal_entry(
            tmp_path,
            message,
            recorded_at="2026-11-25T09:11:00Z",
        )
        with pytest.raises(AssetError) as error:
            append_journal_entry(
                tmp_path,
                message,
                recorded_at="2026-11-25T09:11:01Z",
            )
        assert error.value.code == PRECONDITION_FAILED
        assert len(read_journal_entries(journal_path(tmp_path))) == 1
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_replay_journal_refuses_stale_packet_hash(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = dict(status["review_digests"])
        key = "ck.inflation.contribution_to_hicp"
        entry = entry_from_message(
            pilot_review_decision_message(
                status["knowledge"],
                task_id="task-202611250906",
                canonical_key=key,
                decision="rejeter",
                checklist={name: False for name in CHECKLIST_KEYS},
            ),
            recorded_at="2026-11-25T09:06:00Z",
        )
        entry["packet_hash"] = "0" * 64
        journal_path(tmp_path).parent.mkdir(parents=True, exist_ok=True)
        journal_path(tmp_path).write_text(json.dumps(entry) + "\n", encoding="utf-8")
        with pytest.raises(AssetError) as error:
            replay_pilot_review_journal(status["knowledge"], journal_path(tmp_path))
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens