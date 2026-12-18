"""Contribution annuelle IPCH. Manuel Eurostat 2024, §8.6.3, équations 8.41, 8.42 et 8.4c.

Le glissement annuel d'un indice chaîné n'est pas une moyenne pondérée des
glissements des postes. La contribution additive est la somme du terme de
l'année courante et du terme de l'année précédente (Ribe).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Sequence

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError

FORMULA = "ribe_8_42"
PERMILLE = Decimal("1000")
HUNDRED = Decimal("100")


def sum_points(values: Sequence[str]) -> Decimal:
    if not isinstance(values, (list, tuple)) or not values:
        raise AssetError(INPUT_INVALID, "somme de contributions vide")
    total = Decimal("0")
    for index, item in enumerate(values):
        total += decimal(item, f"values[{index}]")
    return total


def _index(inputs: dict, key: str) -> Decimal:
    value = decimal(inputs.get(key), key)
    if value == 0:
        raise AssetError(OUT_OF_DOMAIN, f"{key} nul")
    return value


def ribe_annual(inputs: dict) -> dict:
    period = require_text(inputs.get("period"), "period")
    if len(period) != 7 or period[4] != "-":
        raise AssetError(INPUT_INVALID, "période mensuelle YYYY-MM obligatoire")
    year_text, month_text = period.split("-")
    if not year_text.isdigit() or not month_text.isdigit():
        raise AssetError(INPUT_INVALID, "période mensuelle YYYY-MM obligatoire")
    year = int(year_text)
    month = int(month_text)
    if not 1 <= month <= 12:
        raise AssetError(INPUT_INVALID, "mois hors 1..12")
    weight_year = require_text(inputs.get("weight_year"), "weight_year")
    if weight_year != year_text:
        raise AssetError(
            OUT_OF_DOMAIN,
            f"poids {weight_year} refusés sur {period}",
        )
    item_now = _index(inputs, "index_item")
    item_dec = _index(inputs, "index_item_dec_prev")
    item_same = _index(inputs, "index_item_same_prev")
    item_dec2 = _index(inputs, "index_item_dec_prev2")
    total_dec = _index(inputs, "index_total_dec_prev")
    total_same = _index(inputs, "index_total_same_prev")
    total_dec2 = _index(inputs, "index_total_dec_prev2")
    weight_this = decimal(inputs.get("weight_this_permille"), "weight_this_permille") / PERMILLE
    weight_prev = decimal(inputs.get("weight_prev_permille"), "weight_prev_permille") / PERMILLE
    this_year = (total_dec / total_same) * (item_now / item_dec - 1) * weight_this
    updated = weight_prev * (item_same / item_dec2) / (total_same / total_dec2)
    last_year = (item_dec / item_same - 1) * updated
    value = (this_year + last_year) * HUNDRED
    return {
        "value": value,
        "unit": "PC_PNT",
        "formula": FORMULA,
        "period": period,
        "weight_year": weight_year,
        "this_year_term": this_year * HUNDRED,
        "last_year_term": last_year * HUNDRED,
    }
