"""S10.2 — dump et restauration. Chaîne du journal vérifiée après rechargement."""

from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.library.files import BlobStore
from asset_ia.backup.restore import (
    RECOVERY_ORDER,
    dump_blobs,
    dump_journal,
    restore_blobs,
    restore_journal,
)
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.journal import EventLog
from asset_ia.security.review import review_guide_72


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
ROOT = Path(__file__).resolve().parents[1]


def test_journal_restores_and_verifies_chain():
    clock = Clock(START)
    log = EventLog(clock)
    log.append(actor="orchestrator", action="object.register", object_id="doc-2026-000123")
    log.append(actor="orchestrator", action="run.start", object_id="run-20261118-000001")
    payload = dump_journal(log)
    restored = restore_journal(clock, payload)
    restored.verify()
    assert [event["row_hash"] for event in restored.events] == [
        event["row_hash"] for event in log.events
    ]


def test_tampered_restore_is_refused():
    clock = Clock(START)
    log = EventLog(clock)
    log.append(actor="orchestrator", action="object.register", object_id="doc-2026-000123")
    payload = dump_journal(log)
    payload["events"][0]["action"] = "falsifie"
    try:
        restore_journal(clock, payload)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("journal altéré restauré")


def test_blobs_restore_matches_hashes(tmp_path):
    source = BlobStore(tmp_path / "src")
    data = b"%PDF-1.4 test"
    digest = "a" * 64
    path = source.put(digest, data, ".pdf")
    dump = dump_blobs(source)
    assert dump["files"][0]["sha256"]
    target = BlobStore(tmp_path / "dst")
    restore_blobs(target, source, dump)
    restored_path = Path(target.root) / Path(path).name
    assert restored_path.read_bytes() == data


def test_recovery_order_and_guide_72_item_14():
    assert RECOVERY_ORDER[0] == "base"
    assert "journal" in RECOVERY_ORDER
    report = review_guide_72(ROOT)
    item = next(row for row in report["items"] if row["id"] == 14)
    assert item["status"] == "held"
    assert report["gaps"] == []
