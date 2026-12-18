# Rapport — contrats index et revue partagée pilote IPCH

Étape : valider `pilot_review_index` ; aligner coverage orchestrateur sur `preflight_public`.

Résumé : `pilot_review_index.v1.json` impose la sortie de `scripts/pilot_review_index.py` via `review_index()`. `pilot_revue_shared.v1.json` fixe les cinq champs communs entre `preflight_public` et `coverage` de `hicp_surveillance`. Parcours **P** vérifie l’égalité revue partagée sur corpus déposé et `coverage.e15_status` vs `pilot_e15_status.py`. Aucune décision automatisée ; E-15 inchangé.

Fichiers : `contracts/pilot_review_index.v1.json`, `contracts/pilot_revue_shared.v1.json`, `src/asset_ia/product/pilot_preflight.py`, `scripts/pilot_review_index.py`, `tests/e2e/test_parcours_p_hicp_orchestrator_preflight.py`, matrice 7.1.

Tests : parcours I (schéma index), parcours P, fixture `test_pilot_preflight_public.py`. Suite : **890 passed, 1 skipped** (parcours K). Validées : aucune.