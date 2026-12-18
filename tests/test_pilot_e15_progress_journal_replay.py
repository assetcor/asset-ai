"""Progression E-15 baisse après replay journal sur corpus minimal."""

import hashlib
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.clock import Clock
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_review_decision_message
from asset_ia.product.pilot_e15_progress import e15_progress_from_status
from asset_ia.product.pilot_e15_status import e15_status_from_public
from asset_ia.product.pilot_preflight import (
    preflight_public_from_build,
    revue_shared_from_build,
)
from asset_ia.product.pilot_review_journal import append_journal_entry


def _pilot_fixture(tmp_path: Path):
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


def _public_from_status(tmp_path: Path, status: dict) -> dict:
    shared = revue_shared_from_build(status, tmp_path)
    return preflight_public_from_build(status, shared)


def test_review_pending_drops_after_one_journal_line(tmp_path: Path):
    pilot, saved = _pilot_fixture(tmp_path)
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        pilot.SCREEN_DIGESTS = dict(status["review_digests"])
        before = e15_progress_from_status(
            e15_status_from_public(_public_from_status(tmp_path, status))
        )
        pending_before = before["review_decisions_pending"]
        assert pending_before >= 1
        key = status["in_review"][0]
        pilot.SCREEN_DIGESTS = {}
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611251000",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        append_journal_entry(tmp_path, message, recorded_at="2026-11-25T10:00:00Z")
        again = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        pilot.SCREEN_DIGESTS = dict(again["review_digests"])
        after = e15_progress_from_status(
            e15_status_from_public(_public_from_status(tmp_path, again))
        )
        assert after["journal_line_count"] == 1
        assert after["review_decisions_pending"] == pending_before - 1
        assert after["human_actions_count"] == before["human_actions_count"] - 1
    finally:
        pilot.DIFFERENTIAL = saved[0]
        pilot.RELEASE_PINS = saved[1]
        pilot.SNAPSHOT_PINS = saved[2]
        pilot.DOCUMENT_PINS = saved[3]
        pilot.SCREEN_DIGESTS = saved[4]