"""Routage déterministe. Aucun modèle de langage ne choisit une formule."""

from __future__ import annotations

from asset_ia.aqe.pipeline import RoutePlan, plan
from asset_ia.aqe.registry import default_registry
from asset_ia.aqe.spec import MethodSpec
from asset_ia.errors import PRECONDITION_FAILED, AssetError


def route(method_id: str) -> MethodSpec:
    if not method_id:
        raise AssetError(PRECONDITION_FAILED, "method_id vide")
    return default_registry().get(method_id)


__all__ = ["RoutePlan", "plan", "route"]
