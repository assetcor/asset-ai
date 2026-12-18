"""Lecture d'une série. NA distinct de zéro. Pas de comblement silencieux."""

from __future__ import annotations

from decimal import Decimal
from typing import List, Optional, Tuple

from asset_ia.aqe.money import decimal
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, PRECONDITION_FAILED, AssetError

MISSING = object()


def read_series(values: object, label: str = "values") -> List[Optional[Decimal]]:
    if not isinstance(values, (list, tuple)) or not values:
        raise AssetError(INPUT_INVALID, f"{label} exige une liste non vide")
    series = []
    for index, item in enumerate(values):
        if item is None or item == "" or item == "NA":
            series.append(None)
            continue
        series.append(decimal(item, f"{label}[{index}]"))
    return series


def observed(series: List[Optional[Decimal]], policy: str) -> Tuple[List[Decimal], int]:
    missing = sum(1 for item in series if item is None)
    if missing and policy == "refuse":
        raise AssetError(INSUFFICIENT_DATA, "valeurs manquantes : comblement silencieux interdit")
    if missing and policy != "drop":
        raise AssetError(
            PRECONDITION_FAILED,
            "traitement des manquants non précisé (refuse ou drop)",
        )
    kept = [item for item in series if item is not None]
    if not kept:
        raise AssetError(INSUFFICIENT_DATA, "série vide après exclusion des manquants")
    return kept, missing
