# Rapport — `e15_derived_from_status`

Étape : une seule dérivation pour human_actions, e15_progress et next_action.

Résumé : `pilot_e15_derived.e15_derived_from_status` alimente `pilot_hicp_checks_run`, `orchestrator_hicp_surveillance`, `pilot_hicp_indicators_ok` et la partie `next_action`/`progress` de `e15_gate_blocker_from_status`. Évite la dérive entre checks, orchestrateur et 7.6.

Fichiers : `src/asset_ia/product/pilot_e15_derived.py`, `tests/test_pilot_e15_derived.py`.

Tests : unitaire alignement avec les trois builders. E2E inchangés (régression). Validées : aucune.