"""Les constantes du rapport IPCH sortent du code."""

from decimal import Decimal

from asset_ia.aqe.f14.contribution import FORMULA
from asset_ia.product.hicp_constants import sourced_constants
from asset_ia.product.hicp_sd import CUTOFF_MONTH, TOLERANCE


def test_every_constant_names_its_source():
    rows = sourced_constants()
    by_name = {row["name"]: row for row in rows}
    assert by_name["formula"]["value"] == FORMULA
    assert by_name["cutoff_month"]["value"] == CUTOFF_MONTH
    assert Decimal(by_name["additivity_tolerance"]["value"]) == TOLERANCE
    assert all(row["source"].startswith("src/asset_ia/") for row in rows)
    assert "expires_on" not in by_name
