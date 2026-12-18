"""Valeurs numériques : pas de flottant pour une grandeur."""

from __future__ import annotations

from decimal import Decimal
from typing import Any

from asset_ia.errors import INPUT_INVALID, AssetError


def freeze(value: Any) -> Any:
    if isinstance(value, Decimal):
        return format(value, "f")
    if isinstance(value, dict):
        return {key: freeze(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [freeze(item) for item in value]
    return value


def reject_floats(value: Any, path: str) -> None:
    if isinstance(value, float):
        raise AssetError(
            INPUT_INVALID,
            f"{path} est un flottant ; utiliser une chaîne décimale",
        )
    if isinstance(value, Decimal):
        return
    if isinstance(value, dict):
        for key, item in value.items():
            reject_floats(item, f"{path}.{key}")
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value):
            reject_floats(item, f"{path}[{index}]")
