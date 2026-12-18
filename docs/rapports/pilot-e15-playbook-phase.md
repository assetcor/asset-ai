# Rapport — `pilot_e15_playbook_phase`

Étape : indiquer la phase playbook E-15 et le document à suivre.

Résumé : dérivé du snapshot opérateur ; `phase` = `next_action.kind` ou `clear` si plus de blockers. `playbook_doc` pointe vers le guide opérateur ou le playbook post-datée. Contrat `pilot_e15_playbook_phase.v1.json`.

Fichiers : `src/asset_ia/product/pilot_e15_playbook_phase.py`, `scripts/pilot_e15_playbook_phase.py`, tests unitaire + e2e déposé.

Tests : e2e `dated_fiche` sur dépôt actuel. Validées : aucune.