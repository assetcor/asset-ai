"""Worksheets S5.2 signées sur corpus (notes/), lecture seule."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_adr_0024_corpus_worksheet import (
    contribution_checklist_relative_path,
)
from asset_ia.product.pilot_vague1_publication_preflight import (
    VAGUE1_PUBLICATION_SIX_KEYS,
)

_SIGNED_CHECKLIST_REL: dict[str, str] = {
    "ck.inflation.biens_hors_energie_label": (
        "notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json"
    ),
    "ck.inflation.classification_break": (
        "notes/pilot_checklist_complements_classification_break_2026-12-16.json"
    ),
    "ck.inflation.cutoff_september_2026": (
        "notes/pilot_checklist_complements_cutoff_september_2026_2026-12-16.json"
    ),
    "ck.inflation.hicp_euro_area": (
        "notes/pilot_checklist_complements_hicp_euro_area_2026-12-16.json"
    ),
    "ck.inflation.non_energy_components_label": (
        "notes/pilot_checklist_complements_non_energy_components_label_2026-12-15.json"
    ),
}

_CHECKLIST_FIELD_COUNT = 7


def _count_checklist_bools(checklist: dict) -> tuple[int, int]:
    trues = sum(1 for value in checklist.values() if value is True)
    falses = sum(1 for value in checklist.values() if value is False)
    return trues, falses


def signed_checklist_relative_path(corpus_root: Path, canonical_key: str) -> str | None:
    """Chemin relatif corpus si worksheet présente et valide schéma S5.2."""
    if canonical_key == "ck.inflation.contribution_to_hicp":
        return contribution_checklist_relative_path(corpus_root)
    rel = _SIGNED_CHECKLIST_REL.get(canonical_key)
    if rel is None:
        return None
    path = corpus_root / rel
    if not path.is_file():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    validate("pilot_review_checklist.v1.json", payload)
    return rel


def corpus_checklist_status_row(corpus_root: Path, canonical_key: str, *, order: int) -> dict:
    rel = signed_checklist_relative_path(corpus_root, canonical_key)
    expected = _SIGNED_CHECKLIST_REL.get(canonical_key)
    if canonical_key == "ck.inflation.contribution_to_hicp":
        expected = "notes/pilot_checklist_complements_contribution_worksheet_2026-12-15.json"
    row = {
        "order": order,
        "canonical_key": canonical_key,
        "expected_relative_path": expected,
        "present": rel is not None,
        "relative_path": rel,
        "true_count": 0,
        "false_count": 0,
        "all_true": False,
    }
    if rel is None:
        return row
    path = corpus_root / rel
    payload = json.loads(path.read_text(encoding="utf-8"))
    validate("pilot_review_checklist.v1.json", payload)
    trues, falses = _count_checklist_bools(payload)
    row["true_count"] = trues
    row["false_count"] = falses
    row["all_true"] = trues == _CHECKLIST_FIELD_COUNT and falses == 0
    return row


def six_fiche_order_entries() -> list[dict]:
    return [
        {"order": order, "canonical_key": key}
        for order, key in enumerate(VAGUE1_PUBLICATION_SIX_KEYS, start=1)
    ]


def corpus_checklist_status_for_pilot(corpus_root: Path) -> dict:
    """État worksheets sans rebuild HICP (fichiers notes/ uniquement)."""
    return corpus_checklist_status_payload(corpus_root, six_fiche_order_entries())


def corpus_checklist_status_payload(corpus_root: Path, six_fiches: list[dict]) -> dict:
    rows = [
        corpus_checklist_status_row(
            corpus_root, entry["canonical_key"], order=entry["order"]
        )
        for entry in six_fiches
    ]
    payload = {
        "rows": rows,
        "all_present": all(row["present"] for row in rows),
        "all_all_true": all(row["all_true"] for row in rows if row["present"]),
    }
    validate("pilot_vague1_corpus_checklists_status.v1.json", payload)
    return payload