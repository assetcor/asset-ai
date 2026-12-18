"""Partie 5.10 — rattachement Play ↔ AQE. F4.13 sans formule. F19.11 ≠ niveaux Play."""

from asset_ia.akb.asset_play.aqe_bind import bind_report, bindings_for, split_status_axes
from asset_ia.akb.asset_play.report import LEVELS, load_aai_v3
from asset_ia.aqe.f19.confidence import STATUSES
from asset_ia.aqe.registry import default_registry
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError


def test_duree_and_apres_lot_bind_to_f4_13_without_inventing_a_formula():
    registry = default_registry()
    for key in ("duree", "apres_lot"):
        item = bindings_for(key)
        assert item["method_id"] == "f4.behavior.investors"
        spec = registry.get(item["method_id"])
        assert spec.implementation_status == "specifie"
        assert "F4.13" in (item.get("gap") or "")


def test_f4_13_compute_stays_out_of_domain():
    from asset_ia.aqe.engine import Engine

    envelope = Engine().compute(
        method_id="f4.behavior.investors",
        task_id="task-0041",
        inputs={"object_id": "doc-2026-000123", "as_of": "2026-11-16T00:00:00Z", "unit": "1"},
    )
    assert envelope["error"]["code"] == OUT_OF_DOMAIN


def test_play_levels_are_not_confidence_status():
    for level in LEVELS:
        axes = split_status_axes(level)
        assert axes["report_level"] == level
        assert axes["confidence_status"] is None
        assert "F19.11" in axes["note"]
    assert STATUSES.isdisjoint(LEVELS)
    try:
        split_status_axes("eleve")
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("confidence_status accepté comme niveau Play")


def test_bound_report_keeps_play_level_off_the_confidence_axis():
    bound = bind_report(load_aai_v3())
    duree = next(row for row in bound if row["key"] == "duree")
    assert duree["method_id"] == "f4.behavior.investors"
    assert duree["status_axes"]["report_level"] == "indicatif"
    assert duree["status_axes"]["confidence_status"] is None
    assert duree["method_version"] == default_registry().get("f4.behavior.investors").method_version
