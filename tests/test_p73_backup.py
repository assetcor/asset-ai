"""Partie 7.3 — sauvegardes et reprise. Fréquence non inventée (V-GV-03)."""

from datetime import datetime, timezone

from asset_ia.backup.restore import GUIDE_RECOVERY_ORDER, RECOVERY_ORDER, dump_journal, restore_journal
from asset_ia.clock import Clock
from asset_ia.contracts import load_json
from asset_ia.governance.journal import EventLog


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def test_guide_7_3_order_and_declared_file_step():
    payload = load_json("recovery_7_3.v1.json")
    assert payload["guide_order"] == [
        "base",
        "politiques",
        "journal",
        "registres",
        "adaptateurs",
        "agents",
    ]
    assert tuple(payload["guide_order"]) == GUIDE_RECOVERY_ORDER
    assert payload["frequency"] is None
    assert payload["open"] == ["V-GV-03"]
    assert payload["hosted_restore"] is False
    extras = {item["id"] for item in payload["extra_steps"]}
    assert extras == {"fichiers"}
    assert "fichiers" in RECOVERY_ORDER
    assert RECOVERY_ORDER[0] == "base"
    assert RECOVERY_ORDER[-1] == "agents"


def test_journal_chain_is_verified_after_restore():
    clock = Clock(START)
    log = EventLog(clock)
    log.append(actor="orchestrator", action="object.register", object_id="doc-2026-000123")
    restored = restore_journal(clock, dump_journal(log))
    restored.verify()
    assert restored.events[0]["row_hash"] == log.events[0]["row_hash"]
