"""Lacunes S9.2. Compte le dépôt ; n'importe aucune fiche."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from asset_ia.akb.knowledge.vocab import WAVE1_TYPES
from asset_ia.values import reject_floats

THEME_PATH = Path(__file__).resolve().parents[3] / "docs" / "produit" / "theme.json"
CRITICAL_TYPES = frozenset({"parametre_date", "regle_operationnelle"})
FAMILIES = frozenset({"A", "B", "C", "D"})
FAMILY_NEEDS = {
    "A": ("sectoriel", "definition"),
    "B": ("parametre_date", "methode", "definition"),
    "C": ("definition", "methode", "formule"),
    "D": ("definition", "methode", "formule", "limite"),
}


def load_theme(path: Optional[Path] = None) -> dict:
    payload = json.loads((path or THEME_PATH).read_text(encoding="utf-8"))
    return {
        "family": payload.get("family"),
        "question": payload.get("question"),
        "audience": payload.get("audience"),
        "client": payload.get("client"),
        "period_start": payload.get("period_start"),
        "period_end": payload.get("period_end"),
        "scope": payload.get("scope"),
        "form": payload.get("form"),
        "a08": payload.get("a08"),
        "cutoff_rule": payload.get("cutoff_rule"),
        "series": payload.get("series"),
        "classification": payload.get("classification"),
        "components": payload.get("components"),
        "register_mode": payload.get("register_mode"),
        "causality": payload.get("causality"),
        "data_deposit": payload.get("data_deposit"),
        "aqe_control": payload.get("aqe_control"),
    }


def inventory(*, knowledge=None, library=None, theme: Optional[dict] = None) -> dict:
    chosen = theme if theme is not None else load_theme()
    gaps = []
    if chosen.get("family") not in FAMILIES or not chosen.get("question") or not chosen.get("client"):
        gaps.append("theme_undecided")
    items = list(knowledge.items.values()) if knowledge is not None else []
    validated_by_type = {item_type: 0 for item_type in sorted(WAVE1_TYPES)}
    for item in items:
        item_type = item["item_type"]
        if item.get("status") == "validated" and item_type in validated_by_type:
            validated_by_type[item_type] += 1
    validated_critical = sum(validated_by_type[item_type] for item_type in CRITICAL_TYPES)
    if validated_critical < 1:
        gaps.append("validated_critical_missing")
    documents = 0 if library is None else len(library.documents)
    if documents < 1:
        gaps.append("corpus_empty")
    family = chosen.get("family")
    if family in FAMILY_NEEDS:
        missing_types = [
            item_type
            for item_type in FAMILY_NEEDS[family]
            if validated_by_type.get(item_type, 0) < 1
        ]
        if missing_types:
            gaps.append("family_fiches_missing")
    else:
        missing_types = []
    payload = {
        "theme": {
            "family": chosen.get("family"),
            "question": chosen.get("question"),
            "client": chosen.get("client"),
        },
        "knowledge": {
            "items_total": len(items),
            "validated_critical": validated_critical,
            "validated_by_type": validated_by_type,
        },
        "library": {"documents": documents},
        "family_needs": list(FAMILY_NEEDS.get(family, ())),
        "family_missing_types": missing_types,
        "gaps": gaps,
        "kp06": "paramètres datés : expiration obligatoire ; pas d'import sans source primaire relue",
        "completed": False,
    }
    reject_floats(payload, "s92_inventory")
    return payload
