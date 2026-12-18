"""Modèle worksheet décision ADR-0024 (lecture seule)."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_vague1_sd_decision_hint import sd_decision_hint_payload

EXAMPLE_REL = Path("docs/produit/adr-0024-worksheet.example.json")


def adr_0024_worksheet_template_payload(corpus_root: Path, *, repo_root: Path) -> dict:
    hint = sd_decision_hint_payload(corpus_root)
    example_path = repo_root / EXAMPLE_REL
    template = json.loads(example_path.read_text(encoding="utf-8"))
    template["transcription_gap_count_at_decision"] = hint["transcription_gap_count"]
    payload = {
        "worksheet_template": template,
        "hint": {
            "adr_doc": hint["adr_doc"],
            "status": hint["status"],
            "operator_options": hint["operator_options"],
        },
        "operator_note": (
            "Renseigner decision (accept_for_pilot|correct_sd_deposit), "
            "recorded_at ISO UTC, rationale — sauvegarde humaine (ex. notes/ sur corpus), "
            "pas d'écriture agent sans ordre explicite."
        ),
    }
    validate("pilot_adr_0024_worksheet_template.v1.json", payload)
    return payload