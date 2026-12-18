"""Garde db-push AKB. ADR-0019. Jamais Play. N'appelle pas l'API ici."""

from __future__ import annotations

from typing import Optional

from asset_ia.errors import OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError


def assert_akb_project(target_ref: str, expected: Optional[str]) -> None:
    if not expected:
        raise AssetError(
            PRECONDITION_FAILED,
            "AKB_SUPABASE_PROJECT_REF absent : pas de db-push",
        )
    if target_ref != expected:
        raise AssetError(
            OUT_OF_DOMAIN,
            "projet cible n'est pas l'AKB : refus de db-push",
        )
