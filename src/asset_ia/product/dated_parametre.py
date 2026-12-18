"""Date d'expiration de la fiche parametre_date IPCH. Saisie humaine seulement."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

DATED_KEY = "ck.inflation.ea_energy_aat_neig_services_2025_2026"
DECISION_PATH = Path(__file__).resolve().parents[3] / "docs" / "produit" / "dated_parametre_ipch.json"


def load_dated_parametre_decision(*, path: Optional[Path] = None) -> Optional[dict]:
    source_path = path or DECISION_PATH
    if not source_path.is_file():
        raise AssetError(PRECONDITION_FAILED, "décision expires_on absente du dépôt produit")
    payload = json.loads(source_path.read_text(encoding="utf-8"))
    validate("dated_parametre_ipch.v1.json", payload)
    if payload["canonical_key"] != DATED_KEY:
        raise AssetError(INPUT_INVALID, "clé de fiche datée inattendue")
    if payload.get("expires_on") is None:
        return None
    for field in ("source", "recorded_at"):
        if not payload.get(field):
            raise AssetError(INPUT_INVALID, "source et recorded_at obligatoires avec expires_on")
    return payload