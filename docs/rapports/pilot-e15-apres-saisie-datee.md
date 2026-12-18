# Rapport — playbook post-saisie datée E-15

Étape : documenter la suite humaine après `expires_on` (sans automatiser ni inventer la date).

Résumé : `docs/produit/pilot-e15-apres-saisie-datee.md` enchaîne rebuild, parcours **K**, checks, prepare/append, gate `--require-human-clear` code 0. Test unitaire : `import_ready` produit = condition skip parcours **K**.

Fichiers : `tests/test_pilot_e15_parcours_k_precondition.py`, `docs/produit/vague1-candidates.md`.

Tests : `test_pilot_e15_parcours_k_precondition.py`. Validées : aucune. Écart **E-15** levé seulement après exécution humaine du playbook.