"""Graines. F10.11. PCG64 n'est pas encore branché : on enregistre, on ne tire pas."""

from __future__ import annotations

from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError


def compute(inputs: dict) -> dict:
    seed = inputs.get("seed")
    if seed is None or seed == "":
        raise AssetError(AMBIGUOUS_INPUT, "graine obligatoire pour un tirage")
    if isinstance(seed, bool) or not isinstance(seed, (int, str)):
        raise AssetError(INPUT_INVALID, "graine illisible")
    return {"value": str(seed), "unit": "1", "generator": "pcg64_unwired"}
