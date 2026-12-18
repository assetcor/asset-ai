# Rapport — script `pilot_hicp_checks.sh`

Étape : enchaînement verify + preflight `--strict` pour le relecteur humain.

Résumé : `bash scripts/pilot_hicp_checks.sh` appelle `pilot_hicp_checks_run.py` (un rebuild pilote) et imprime six JSON validés : verify, preflight, `e15_status`, `human_actions`, `e15_progress`, `next_action` (via `e15_derived_from_status`). Même garde-fous que verify + preflight `--strict` ; pas de `--pristine-deposited`, aucune décision ni append journal. Parcours **O** et **T** sur corpus déposé.

Écarts : inchangés (**E-15** humain). Huit empreintes déposées non réécrites.

Fichiers : `scripts/pilot_hicp_checks.sh`, `scripts/pilot_hicp_checks_run.py`, `tests/test_scripts_pilot_hicp_checks.py`, `tests/test_pilot_hicp_checks_run.py`, `tests/e2e/test_parcours_o_hicp_checks.py`, `tests/e2e/test_parcours_t_hicp_checks_contracts.py`, `docs/produit/pilot-revue-workflow.md`.

Tests : `test_scripts_pilot_hicp_checks.py`, parcours O e2e. Suite : **888 passed, 1 skipped** (parcours K). Validées : aucune.