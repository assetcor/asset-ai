"""Grandeurs décimales. Aucun flottant binaire."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Iterable, List

from asset_ia.errors import INPUT_INVALID, AssetError

TWELVE = Decimal("1e-12")


def decimal(value: object, label: str) -> Decimal:
    if isinstance(value, bool) or isinstance(value, float):
        raise AssetError(INPUT_INVALID, f"{label} est un flottant ; utiliser une chaîne décimale")
    if value is None:
        raise AssetError(INPUT_INVALID, f"{label} est obligatoire")
    try:
        if isinstance(value, Decimal):
            amount = value
        elif isinstance(value, int):
            amount = Decimal(value)
        elif isinstance(value, str):
            amount = Decimal(value)
        else:
            raise AssetError(INPUT_INVALID, f"{label} illisible")
    except (InvalidOperation, ValueError) as error:
        raise AssetError(INPUT_INVALID, f"{label} n'est pas un décimal") from error
    if not amount.is_finite():
        raise AssetError(INPUT_INVALID, f"{label} n'est pas fini")
    return amount


def decimals(values: object, label: str) -> List[Decimal]:
    if not isinstance(values, (list, tuple)) or not values:
        raise AssetError(INPUT_INVALID, f"{label} exige une liste non vide")
    return [decimal(item, f"{label}[{index}]") for index, item in enumerate(values)]


def require_text(value: object, label: str, allowed: Iterable[str] | None = None) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AssetError(INPUT_INVALID, f"{label} est obligatoire")
    if allowed is not None and value not in set(allowed):
        raise AssetError(INPUT_INVALID, f"{label} inconnu : {value}")
    return value
