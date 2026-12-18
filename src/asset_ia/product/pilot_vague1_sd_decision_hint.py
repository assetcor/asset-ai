"""Indicateur opérateur — décision ADR-0024 (écarts transcription SD)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_adr_0024_corpus_worksheet import load_adr_0024_corpus_worksheet
from asset_ia.product.pilot_hicp_sd_reverify import reverify_deposited_sd
from asset_ia.product.pilot_vague1_priorities import CONTRIBUTION_KEY

ADR_ID = "ADR-0024"
ADR_DOC = "docs/decisions/ADR-0024-sd-transcription-gaps-pilote.md"
OPERATOR_DOC = "docs/produit/vague1-revue-contribution.md"
PROCEDURES_DOC = "docs/produit/adr-0024-procedures.md"
WORKSHEET_CLI = "scripts/pilot_vague1_sd_decision_worksheet_template.py"


def sd_decision_hint_payload(corpus_root: Path) -> dict:
    sd = reverify_deposited_sd(corpus_root)
    gap_count = len(sd["transcription_gaps"])
    status = "clear" if gap_count == 0 else "decision_pending"
    corpus_worksheet = load_adr_0024_corpus_worksheet(corpus_root)
    payload = {
        "adr_id": ADR_ID,
        "adr_doc": ADR_DOC,
        "operator_doc": OPERATOR_DOC,
        "procedures_doc": PROCEDURES_DOC,
        "worksheet_cli": WORKSHEET_CLI,
        "canonical_key": CONTRIBUTION_KEY,
        "status": status,
        "transcription_gap_count": gap_count,
        "transcription_gaps": sd["transcription_gaps"],
        "differential_matches_pinned_controle": sd["differential_matches_pinned_controle"],
        "operator_options": ["accept_for_pilot", "correct_sd_deposit"],
    }
    if corpus_worksheet is not None:
        payload["corpus_worksheet"] = {
            "path": "notes/adr_0024_worksheet.json",
            "decision": corpus_worksheet["decision"],
            "recorded_at": corpus_worksheet["recorded_at"],
        }
    validate("pilot_vague1_sd_decision_hint.v1.json", payload)
    return payload