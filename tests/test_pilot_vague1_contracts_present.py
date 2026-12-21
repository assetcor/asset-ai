"""Contrats vague 1 / dashboard présents dans contracts/."""

from __future__ import annotations

from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CONTRACTS = REPO / "contracts"

_EXPECTED = (
    "pilot_kc06_coverage.v1.json",
    "pilot_vague1_priorities.v1.json",
    "pilot_vague1_next_action.v1.json",
    "pilot_vague1_operator_snapshot.v1.json",
    "pilot_vague1_dated_expiry_hint.v1.json",
    "pilot_vague1_sd_decision_hint.v1.json",
    "pilot_vague1_publication_preflight.v1.json",
    "pilot_vague1_corpus_checklists_status.v1.json",
    "pilot_vague1_publication_packet_index.v1.json",
    "pilot_operator_dashboard.v1.json",
    "pilot_adr_0024_worksheet_template.v1.json",
    "pilot_adr_0024_worksheet_record.v1.json",
    "pilot_dated_vintage_compare.v1.json",
)


def test_vague1_contract_files_exist():
    for name in _EXPECTED:
        assert (CONTRACTS / name).is_file(), name