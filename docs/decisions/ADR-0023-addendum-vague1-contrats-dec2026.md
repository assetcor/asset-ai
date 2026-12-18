# ADR-0023 — Addendum vague 1 / dashboard (déc. 2026)

Complément à **ADR-0023** ; pas de changement aux contrats E-15 listés en décision initiale.

## Contrats validés à l’émission (extension)

| Contrat | CLI / module |
|---------|----------------|
| `pilot_kc06_coverage.v1.json` | `pilot_kc06_coverage.py` |
| `pilot_vague1_priorities.v1.json` | `pilot_vague1_priorities.py` |
| `pilot_vague1_next_action.v1.json` | `pilot_vague1_next_action.py` |
| `pilot_vague1_operator_snapshot.v1.json` | `pilot_vague1_operator_snapshot.py` |
| `pilot_vague1_dated_expiry_hint.v1.json` | `pilot_vague1_dated_expiry_hint.py` |
| `pilot_vague1_sd_decision_hint.v1.json` | `pilot_vague1_sd_decision_hint.py` |
| `pilot_operator_dashboard.v1.json` | `pilot_operator_dashboard.py` |
| `pilot_adr_0024_worksheet_template.v1.json` | `pilot_vague1_sd_decision_worksheet_template.py` |

Reverify SD : sortie `pilot_hicp_sd_reverify.v1.json` (déjà chaînée par smoke vague 1).

## Conséquences

- Scripts dry-run (`pilot_vague1_*_dry_run.sh`, `review_step`) **n’émettent** pas de nouveau contrat : ils appellent `pilot_review_decision` / journal existants.
- `pilot_ecarts_e15_check.sh` : tests régression sur `docs/specs/ecarts.json` (E-15), hors validation JSON stdout.
- Suite pytest mesurée **1022 passed, 5 skipped** (déc. 2026) ; garde `test_ecarts_e15_code_snapshot.py`.

Références : `pilot-produit-index.md`, `vague1-outillage-revue-dec2026.md`.