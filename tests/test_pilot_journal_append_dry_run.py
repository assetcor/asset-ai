import hashlib
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.clock import Clock
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_review_decision_message
from asset_ia.product.pilot_review_journal import journal_path, verify_message_against_pilot_index


def test_dry_run_verify_matches_append_precheck(tmp_path: Path):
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
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611251601",
            canonical_key="ck.inflation.contribution_to_hicp",
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        verify_message_against_pilot_index(tmp_path, message)
        assert not journal_path(tmp_path).is_file()
    finally:
        pilot.DIFFERENTIAL = original