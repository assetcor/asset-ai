import hashlib
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.governance import Governance
from asset_ia.clock import Clock
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates
from asset_ia.product.pilot_preflight import preflight


def test_preflight_matches_build(tmp_path: Path):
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
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        block = preflight(tmp_path)
        assert block["in_review"] == status["in_review"]
        assert block["review_packets"] == status["review_packets"]
        assert block["publishable"] == status["publishable"]
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens