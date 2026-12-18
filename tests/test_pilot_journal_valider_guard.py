"""Garde-fou : une ligne valider manuelle dans le journal fait échouer le rebuild."""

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
from asset_ia.product.hicp_pilot import build_pilot_candidates
from asset_ia.product.pilot_review_journal import journal_path


def test_manual_journal_valider_line_fails_rebuild(tmp_path: Path):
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
    key = "ck.inflation.contribution_to_hicp"
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        digest = status["review_digests"][key]
        entry = {
            "item_id": key,
            "decision": "valider",
            "checklist": {name: True for name in CHECKLIST_KEYS},
            "packet_hash": digest,
            "task_id": "task-202611251701",
            "recorded_at": "2026-11-25T17:01:00Z",
            "actor": "validation",
        }
        journal_path(tmp_path).parent.mkdir(parents=True, exist_ok=True)
        journal_path(tmp_path).write_text(json.dumps(entry) + "\n", encoding="utf-8")
        with pytest.raises(AssetError) as error:
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )
        assert error.value.code == PRECONDITION_FAILED
        assert error.value.cause
    finally:
        pilot.DIFFERENTIAL = original