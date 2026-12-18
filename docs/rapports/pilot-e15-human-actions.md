# Rapport — CLI `pilot_e15_human_actions.py`

Étape : file de tâches humaines dérivée du statut E-15, sans inventer `expires_on` ni poser de décision.

Résumé : `human_actions_from_e15` produit des entrées typées `dated_fiche` (champs manquants lus), `review_decision` (une par `under_review_item_id`), `journal_stale` (lignes périmées). Contrat `pilot_e15_human_actions.v1.json`. Sortie stable avec le même rebuild que `pilot_e15_status.py`.

Fichiers : `src/asset_ia/product/pilot_e15_human_actions.py`, `contracts/pilot_e15_human_actions.v1.json`, `scripts/pilot_e15_human_actions.py`, tests unitaires et e2e déposé.

Tests : `test_pilot_e15_human_actions.py`, `test_pilot_e15_human_actions_deposited.py` (1 fiche datée + six revues sur dépôt actuel). Validées : aucune.

Écarts : **E-15** inchangé (`decision_humaine`). Même dérivation via `e15_derived_from_status` / `e15_surfaces_from_public` (4ᵉ JSON checks, orchestrateur, 7.6) ; parcours **T**, **W**, **P**.