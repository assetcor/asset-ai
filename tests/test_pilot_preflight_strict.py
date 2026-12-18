import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.governance import Governance
from asset_ia.clock import Clock
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates
from asset_ia.product.pilot_review_journal import journal_path
from asset_ia.product.pilot_preflight import strict_preflight_issues


def test_strict_failure_detects_stale_journal(tmp_path: Path):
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
            "task_id": "task-202611251501",
            "recorded_at": "2026-11-25T15:01:00Z",
            "actor": "validation",
        }
        journal_path(tmp_path).parent.mkdir(parents=True, exist_ok=True)
        journal_path(tmp_path).write_text(json.dumps(entry) + "\n", encoding="utf-8")
        payload = {
            "screen_digests_aligned": True,
            "review_journal_hints": {
                "stale_item_ids": [key],
                "historical_item_ids": [],
            },
        }
        assert strict_preflight_issues(payload) is not None
        assert status["in_review"]
    finally:
        pilot.DIFFERENTIAL = original