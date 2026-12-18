"""S10.4 — protocole Standard / Premium. Pas de conclusion sans mesure."""

from datetime import datetime, timezone
from decimal import Decimal

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.evaluation.premium import (
    CRITERIA,
    REPORT_TYPES,
    WEIGHTS,
    conclude,
    run_protocol,
)
from asset_ia.governance.store import Governance
from asset_ia.loop import AssetIA


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def test_grid_weights_sum_to_one():
    total = sum(Decimal(value) for value in WEIGHTS.values())
    assert total == Decimal("1")
    assert set(WEIGHTS) == set(CRITERIA)
    assert len(REPORT_TYPES) == 5


def test_conclude_without_scores_is_insufficient():
    try:
        conclude({"cells": [], "scores": None})
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
    else:
        raise AssertionError("conclusion sans mesure acceptée")


def test_protocol_runs_both_modes_and_does_not_invent_gain(tmp_path):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    system = AssetIA(library=library, knowledge=knowledge)
    report = run_protocol(system)
    assert {cell["mode"] for cell in report["cells"]} == {"standard", "premium"}
    assert len(report["cells"]) == 10
    assert all(cell["status"] == "no_model" for cell in report["cells"])
    assert all(cell["cost_usd"] == "0" for cell in report["cells"])
    assert report["scores"] is None
    assert report["advertised_gain"] == "hypothese_non_mesuree"
    try:
        conclude(report)
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
    assert "0.25" not in str(report["cells"])
