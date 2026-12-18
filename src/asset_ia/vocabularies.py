"""Axes de vocabulaire distincts. GV-14 : un statut n'est pas relu dans un autre axe."""

from __future__ import annotations

from asset_ia.contracts import load_json
from asset_ia.errors import INPUT_INVALID, AssetError


def vocabularies() -> dict:
    return load_json("vocabularies.v1.json")


def axis_values(axis: str) -> frozenset:
    axes = vocabularies()["axes"]
    if axis not in axes:
        raise AssetError(INPUT_INVALID, f"axe de vocabulaire inconnu : {axis}")
    return frozenset(axes[axis])
