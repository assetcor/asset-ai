# Rapport — CLI statut E-15 pilote IPCH

Étape : lecture seule du blocage humain **E-15** (fiche datée + revue corpus).

Résumé : `dated_fiche_status` et `e15_status` agrègent `dated_parametre_ipch.json` (produit) et `preflight_public` sans inventer `expires_on`, sans append journal ni `valider`. Sortie validée par `pilot_e15_status.v1.json`. Deux scripts : `pilot_dated_parametre_status.py` (produit seul), `pilot_e15_status.py` (`ASSET_IA_CORPUS_ROOT`).

Fichiers : `src/asset_ia/product/pilot_e15_status.py`, `contracts/pilot_e15_status.v1.json`, `scripts/pilot_dated_parametre_status.py`, `scripts/pilot_e15_status.py`, `docs/produit/pilot-revue-workflow.md`.

Tests : `tests/test_pilot_e15_status.py` (unitaire fiche datée), `tests/e2e/test_pilot_e15_status_deposited.py` (corpus déposé : `import_ready` faux, `pristine_deposited` vrai, six en revue, journal vide). Suite : **907 passed, 1 skipped**. Validées : aucune.

Écarts : **E-15** inchangé (`decision_humaine`). Huit empreintes déposées non réécrites ; `--pristine-deposited` reste hors `pilot_hicp_checks.sh` après la première ligne journal. Voir aussi `docs/rapports/pilot-hicp-checks-e15-bundle.md` (troisième JSON dans checks).