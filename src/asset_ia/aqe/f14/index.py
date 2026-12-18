"""Laspeyres, Paasche, Fisher. F14.1. P_L = Σp1q0/Σp0q0 ; P_P = Σp1q1/Σp0q1."""

from __future__ import annotations

from decimal import Decimal
from typing import List, Sequence

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError

KINDS = frozenset({"laspeyres", "paasche", "fisher"})


def _vec(values: object, label: str) -> List[Decimal]:
    if not isinstance(values, (list, tuple)) or not values:
        raise AssetError(INPUT_INVALID, f"{label} exige une liste non vide")
    return [decimal(item, f"{label}[{index}]") for index, item in enumerate(values)]


def _aligned(inputs: dict, keys: Sequence[str]) -> List[List[Decimal]]:
    vectors = [_vec(inputs.get(key), key) for key in keys]
    length = len(vectors[0])
    if any(len(item) != length for item in vectors):
        raise AssetError(INPUT_INVALID, "séries d'indice de longueurs différentes")
    return vectors


def _dot(left: Sequence[Decimal], right: Sequence[Decimal]) -> Decimal:
    return sum(a * b for a, b in zip(left, right))


def laspeyres(p0, p1, q0) -> Decimal:
    den = _dot(p0, q0)
    if den == 0:
        raise AssetError(OUT_OF_DOMAIN, "Laspeyres : panier de base de valeur nulle")
    return _dot(p1, q0) / den


def paasche(p0, p1, q1) -> Decimal:
    den = _dot(p0, q1)
    if den == 0:
        raise AssetError(OUT_OF_DOMAIN, "Paasche : panier courant de valeur nulle")
    return _dot(p1, q1) / den


def fisher(p0, p1, q0, q1) -> Decimal:
    return (laspeyres(p0, p1, q0) * paasche(p0, p1, q1)).sqrt()


def compute(inputs: dict) -> dict:
    kind = require_text(inputs.get("formula"), "formula", KINDS)
    if kind == "laspeyres":
        p0, p1, q0 = _aligned(inputs, ("p0", "p1", "q0"))
        value = laspeyres(p0, p1, q0)
        extras = {}
    elif kind == "paasche":
        p0, p1, q1 = _aligned(inputs, ("p0", "p1", "q1"))
        value = paasche(p0, p1, q1)
        extras = {}
    else:
        p0, p1, q0, q1 = _aligned(inputs, ("p0", "p1", "q0", "q1"))
        pl = laspeyres(p0, p1, q0)
        pp = paasche(p0, p1, q1)
        value = (pl * pp).sqrt()
        extras = {"laspeyres": format(pl, "f"), "paasche": format(pp, "f")}
    payload = {
        "value": value,
        "unit": "1",
        "formula": kind,
        "identity": "indice_valeur = indice_prix × indice_quantite",
    }
    payload.update(extras)
    return payload
