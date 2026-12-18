"""Valeurs convenues pour dated_parametre_ipch.json (écriture humaine / --write explicite)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY, DECISION_PATH

PENDING_EXPIRES_ON = "2027-01-19"
PENDING_SOURCE = (
    "Eurostat, communiqué du 2026-12-17, CSV prc_hicp_ctr/M/PC_PNT/EA et "
    "prc_hicp_minr/M/RCH_A/EA, téléchargé le 2026-12-17"
)


def pending_dated_parametre_payload(*, recorded_at: str) -> dict:
    payload = {
        "canonical_key": DATED_KEY,
        "expires_on": PENDING_EXPIRES_ON,
        "source": PENDING_SOURCE,
        "recorded_at": recorded_at,
    }
    validate("dated_parametre_ipch.v1.json", payload)
    return payload


def preview_pending_dated_parametre() -> dict:
    """Aperçu : recorded_at indique que le fichier produit n'est pas encore écrit."""
    return {
        "canonical_key": DATED_KEY,
        "expires_on": PENDING_EXPIRES_ON,
        "source": PENDING_SOURCE,
        "recorded_at": None,
        "_note": "recorded_at sera l'horodatage UTC ISO à l'écriture (--write).",
    }


def apply_pending_dated_parametre(*, path: Path | None = None) -> dict:
    target = path or DECISION_PATH
    recorded_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    payload = pending_dated_parametre_payload(recorded_at=recorded_at)
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return payload