"""F4.13 comportement des investisseurs. Sous-section cataloguée, pas de formule inventée."""

from __future__ import annotations

from asset_ia.errors import OUT_OF_DOMAIN, AssetError


def compute(_inputs: dict) -> dict:
    raise AssetError(
        OUT_OF_DOMAIN,
        "F4.13 comportement des investisseurs : méthode spécifiée au catalogue, pas encore de formule",
    )
