"""Suggestion de texte pour le champ code de l'écart E-15 dans docs/specs/ecarts.json."""

from __future__ import annotations


ECART_ID = "E-15"
ECART_TARGET_FILE = "docs/specs/ecarts.json"


def ecart_code_hint_payload(progress: dict, *, gate_clear: bool, suite_note: str | None = None) -> dict:
    return {
        "ecart_id": ECART_ID,
        "target_file": ECART_TARGET_FILE,
        "gate_clear": gate_clear,
        "progress": progress,
        "suggested_code": suggest_e15_ecart_code(
            progress, gate_clear=gate_clear, suite_note=suite_note
        ),
    }


def suggest_e15_ecart_code(
    progress: dict,
    *,
    gate_clear: bool,
    suite_note: str | None = None,
) -> str:
    journal = int(progress.get("journal_line_count", 0))
    pending = int(progress.get("review_decisions_pending", 6))
    dated_ready = progress.get("dated_fiche_import_ready") is True
    blockers = progress.get("human_blockers_remaining") is True
    prefix = "Outillage H–Z + E-15 + vague1 (dashboard, dry-run, ADR-0024 template)"
    if suite_note:
        prefix = f"{prefix} ; {suite_note}"
    dated = "dated_fiche import_ready" if dated_ready else "dated_fiche import_ready false"
    if gate_clear and not blockers and journal >= 6 and pending == 0:
        return (
            f"{prefix} ; {dated} ; levée outillage E-15 ; journal 6/6 ; gate 0 ; "
            "publishable false ; aucune fiche validated (pilote)"
        )
    gate = "gate 4" if blockers else "gate ?"
    return (
        f"{prefix} ; {dated} ; phase review_decision ; journal {journal}/6 ; "
        f"{gate} ; review_decisions_pending {pending} ; levée decision_humaine : append ×6 ; "
        "publishable false"
    )