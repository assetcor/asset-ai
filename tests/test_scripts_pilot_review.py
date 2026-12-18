import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.clock import Clock
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_review_decision_from_corpus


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


def test_pilot_review_checklist_contract_rejects_unknown_key():
    payload = {key: False for key in CHECKLIST_KEYS}
    payload["extra"] = False
    with pytest.raises(AssetError) as error:
        validate("pilot_review_checklist.v1.json", payload)
    assert error.value.code == INPUT_INVALID


def test_pilot_review_decision_from_corpus_refuses_item_not_in_review(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    try:
        with pytest.raises(AssetError) as error:
            pilot_review_decision_from_corpus(
                tmp_path,
                item_id="ck.inflation.no_causality",
                decision="rejeter",
                task_id="task-202611250903",
                checklist={key: False for key in CHECKLIST_KEYS},
            )
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_pilot_review_decision_from_corpus_builds_message_for_under_review(tmp_path: Path):
    pilot, original, pins, snapshots, documents, screens = _pilot_fixture(tmp_path)
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        pilot.SCREEN_DIGESTS = dict(status["review_digests"])
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_from_corpus(
            tmp_path,
            item_id=key,
            decision="rejeter",
            task_id="task-202611250903",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        assert message["message_type"] == "knowledge.review.decision"
        assert message["payload"]["item_id"] == key
        assert message["payload"]["packet_hash"] == status["review_digests"][key]
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens