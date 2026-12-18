"""Garde parcours K / e2e post-datée (produit seulement, sans corpus)."""

from __future__ import annotations

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
)


def dated_parcours_guard_payload() -> dict:
    ready = dated_fiche_parcours_ready()
    payload = {
        "parcours_ready": ready,
        "skip_reason": None if ready else DATED_FICHE_PARCOURS_SKIP_REASON,
    }
    validate("pilot_e15_dated_parcours_guard.v1.json", payload)
    return payload