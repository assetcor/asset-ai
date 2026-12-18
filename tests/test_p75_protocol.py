"""Partie 7.5 — protocole Standard / Premium. Pas de gain inventé."""

from decimal import Decimal

from asset_ia.contracts import load_json
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.evaluation.premium import REPORT_TYPES, WEIGHTS, conclude


def test_catalog_matches_guide_7_5():
    catalog = load_json("premium_protocol_7_5.v1.json")
    assert [item["id"] for item in catalog["report_types"]] == [item["id"] for item in REPORT_TYPES]
    assert len(catalog["report_types"]) == 5
    assert [item["percent"] for item in catalog["criteria"]] == [30, 25, 15, 15, 15]
    assert sum(item["percent"] for item in catalog["criteria"]) == 100
    assert sum(Decimal(value) for value in WEIGHTS.values()) == Decimal("1")
    assert catalog["advertised_gain"] == "hypothese_non_mesuree"
    assert catalog["steps"] == [1, 2, 3, 4, 5]


def test_filled_grid_without_model_still_insufficient():
    scores = {key: "0" for key in WEIGHTS}
    try:
        conclude({"scores": scores, "advertised_gain": "0.25"})
    except AssetError as error:
        assert error.code == INSUFFICIENT_DATA
    else:
        raise AssertionError("conclusion Premium inventée")
