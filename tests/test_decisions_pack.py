"""Signatures du 18 novembre 2026. Thème Research encore incomplet."""

import os

import pytest

from asset_ia.akb.knowledge.retrieve import export_item
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ops.akb_push import assert_akb_project
from asset_ia.ops.incidents import classify, raise_occupancy_if_full
from asset_ia.product.gaps import load_theme
from datetime import datetime, timezone


START = datetime(2026, 11, 18, 17, 0, tzinfo=timezone.utc)


def test_theme_is_family_b_pilot_without_validation():
    theme = load_theme()
    assert theme["family"] == "B"
    assert theme["client"] == "aucun, pilote"
    assert theme["question"]


def test_akb_push_refuses_missing_or_wrong_project_id():
    with pytest.raises(AssetError) as missing:
        assert_akb_project("abc", expected=None)
    assert missing.value.code == PRECONDITION_FAILED
    with pytest.raises(AssetError) as wrong:
        assert_akb_project("play-ref", expected="akb-ref")
    assert wrong.value.code == OUT_OF_DOMAIN
    assert_akb_project("akb-ref", expected="akb-ref")


def test_occupancy_alert_needs_measured_cap_and_opens_incident():
    gov = Governance(Clock(START))
    with pytest.raises(AssetError) as caught:
        raise_occupancy_if_full(gov, used_bytes=1, cap_bytes=0)
    assert caught.value.code == INSUFFICIENT_DATA
    assert raise_occupancy_if_full(gov, used_bytes=1, cap_bytes=10) is None
    record = raise_occupancy_if_full(gov, used_bytes=10, cap_bytes=10)
    assert record["kind"] == "storage_occupancy"
    assert classify("storage_occupancy") == "eleve"
    assert os.environ.get("AKB_STORAGE_CAP_BYTES") in (None, "")


def test_k12_cannot_be_exported():
    gov = Governance(Clock(START))
    knowledge = CoreKnowledge(gov)
    with pytest.raises(AssetError) as caught:
        export_item(
            knowledge,
            {
                "item_type": "comportemental_asset_play",
                "canonical_key": "ck.play.example",
            },
        )
    assert caught.value.code == PRECONDITION_FAILED
    assert "K12" in caught.value.cause
