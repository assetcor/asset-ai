# Rapport — smoke opérateur `pilot_e15_smoke.sh`

Étape : une commande pour valider le socle technique E-15 sans lever l’écart humain.

Résumé : snapshot (affiche `E-15 phase: …`), gate `--json` (code 0), gate `--require-human-clear` — code **4** = succès smoke si E-15 ouvert. Pas de `checks.sh` avant append journal.

Fichiers : `scripts/pilot_e15_smoke.sh`, `tests/e2e/test_pilot_e15_smoke_deposited.py`, `tests/test_scripts_pilot_e15_cli.py`.

Tests : e2e déposé, CLI sans corpus. Validées : aucune.