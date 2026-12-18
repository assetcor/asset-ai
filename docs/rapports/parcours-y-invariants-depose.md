# Rapport — parcours Y invariants corpus déposé

Étape : formaliser l’état attendu du dépôt (journal vide) ; ADR-0023.

Résumé : `check_deposited_pilot_invariants` vérifie huit empreintes, six fiches `under_review`, fiche datée bloquée, non publiable, journal vide. Constante `PILOT_DEPOSITED_IN_REVIEW_COUNT`. Parcours **Y** sur `ASSET_IA_CORPUS_ROOT`. ADR-0023 documente les contrats JSON CLI. Après append humain, les invariants ne s’appliquent plus.

Fichiers : `src/asset_ia/product/pilot_preflight.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/e2e/test_parcours_y_hicp_deposited_invariants.py`, `tests/test_pilot_deposited_invariants.py`, `docs/decisions/ADR-0023-contrats-json-cli-pilote-ipch.md`.

Tests : parcours Y, unitaire journal non vide. Suite : **902 passed, 1 skipped** (parcours K). Validées : aucune.