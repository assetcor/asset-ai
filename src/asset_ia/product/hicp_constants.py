"""Constantes du premier rapport. Lues dans le code, jamais saisies à part."""

from __future__ import annotations

from asset_ia.aqe.f14.contribution import FORMULA, PERMILLE
from asset_ia.aqe.methods.f14 import SPECS
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.product.hicp_sd import (
    ADDITIVITY_REPORTED_MAX,
    CONTRIBUTION_UNIT,
    CUTOFF_MONTH,
    PUBLISHED_UNIT,
    RATE_UNIT,
    ROUNDING_HALF,
    TOLERANCE,
    WEIGHT_UNIT,
)

METHOD = next(spec for spec in SPECS if spec.method_id == "f14.hicp.annual_contribution")

_ROWS = (
    ("additivity_tolerance", TOLERANCE, "src/asset_ia/product/hicp_sd.py"),
    ("additivity_reported_max", ADDITIVITY_REPORTED_MAX, "src/asset_ia/product/hicp_sd.py"),
    ("published_unit", PUBLISHED_UNIT, "src/asset_ia/product/hicp_sd.py"),
    ("rounding_half", ROUNDING_HALF, "src/asset_ia/product/hicp_sd.py"),
    ("permille", PERMILLE, "src/asset_ia/aqe/f14/contribution.py"),
    ("formula", FORMULA, "src/asset_ia/aqe/f14/contribution.py"),
    ("method_id", METHOD.method_id, "src/asset_ia/aqe/methods/f14.py"),
    ("method_version", METHOD.method_version, "src/asset_ia/aqe/methods/f14.py"),
    ("cutoff_month", CUTOFF_MONTH, "src/asset_ia/product/hicp_sd.py"),
    ("rate_unit", RATE_UNIT, "src/asset_ia/product/hicp_sd.py"),
    ("contribution_unit", CONTRIBUTION_UNIT, "src/asset_ia/product/hicp_sd.py"),
    ("weight_unit", WEIGHT_UNIT, "src/asset_ia/product/hicp_sd.py"),
)


def sourced_constants() -> list:
    rows = []
    for name, value, source in _ROWS:
        text = format(value, "f") if not isinstance(value, str) else value
        if not name or not text or not source:
            raise AssetError(INPUT_INVALID, "constante sans source")
        rows.append({"name": name, "value": text, "source": source})
    return rows
