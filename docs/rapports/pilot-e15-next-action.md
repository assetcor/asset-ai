# Rapport — `pilot_e15_next_action`

Étape : prochaine action humaine sans exécution automatique.

Résumé : priorité `dated_fiche` → `journal_stale` → `review_decision` (tri stable sur les identifiants). Contrat `pilot_e15_next_action.v1.json`. Test replay journal : `review_decisions_pending` et `human_actions_count` baissent d’une unité après une ligne `rejeter` sur corpus minimal.

Fichiers : `src/asset_ia/product/pilot_e15_next_action.py`, `scripts/pilot_e15_next_action.py`, `tests/test_pilot_e15_progress_journal_replay.py`.

Tests : unitaires next_action, e2e déposé (datée en tête), replay progression. Triangulation checks / orchestrateur / 7.6 : `docs/rapports/pilot-e15-next-action-triangulation.md`. Validées : aucune.