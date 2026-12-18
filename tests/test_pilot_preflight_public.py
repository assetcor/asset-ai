from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.governance import Governance
from asset_ia.clock import Clock
from asset_ia.product.hicp_pilot import build_pilot_candidates
from asset_ia.product.pilot_preflight import (
    preflight,
    preflight_public,
    pilot_hicp_indicators_ok,
    review_index_payload,
    revue_shared_from_build,
    revue_shared_from_public,
)

from datetime import datetime, timezone

import pytest


def test_preflight_public_omits_knowledge_metrics(tmp_path: Path):
    import hashlib

    from asset_ia.product.hicp_import import DIFFERENTIAL

    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original_diff = pilot.DIFFERENTIAL
    original_release = pilot.RELEASE_PINS
    original_snapshot = pilot.SNAPSHOT_PINS
    original_document = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    try:
        full = preflight(tmp_path)
        validate("pilot_hicp_indicators.v1.json", pilot_hicp_indicators_ok(full))
        public = preflight_public(tmp_path)
        validate("pilot_preflight_public.v1.json", public)
        validate("pilot_review_index.v1.json", review_index_payload(public))
        revue_shared_from_public(public)
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert revue_shared_from_build(status, tmp_path) == revue_shared_from_public(public)
        assert "knowledge_metrics" in full
        assert "knowledge_metrics" not in public
        assert public["in_review"] == full["in_review"]
    finally:
        pilot.DIFFERENTIAL = original_diff
        pilot.RELEASE_PINS = original_release
        pilot.SNAPSHOT_PINS = original_snapshot
        pilot.DOCUMENT_PINS = original_document


def test_pilot_preflight_public_contract_rejects_extra_field():
    payload = {
        "publishable": False,
        "dated_blocked": [],
        "in_review": [],
        "review_packets": [],
        "review_journal": {
            "path": "notes/pilot_review_journal.jsonl",
            "present": False,
            "line_count": 0,
            "entries": [],
        },
        "review_journal_hints": {"stale_item_ids": [], "historical_item_ids": []},
        "screen_digests_aligned": True,
        "extra": True,
    }
    with pytest.raises(AssetError) as error:
        validate("pilot_preflight_public.v1.json", payload)
    assert error.value.code == INPUT_INVALID