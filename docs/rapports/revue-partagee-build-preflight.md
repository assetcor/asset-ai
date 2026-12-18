# Rapport — `revue_shared_from_build` source unique

Étape : factoriser la revue partagée ; orchestrateur et preflight alignés.

Résumé : `revue_shared_from_build(status, corpus_root)` valide `pilot_revue_shared.v1.json` et sert à `preflight()` et à `orchestrator_hicp_surveillance`. Parcours **R** : sur corpus déposé, build + shared == `revue_shared_from_public(preflight_public)`. Pas de double sémantique journal/hints. E-15 inchangé.

Fichiers : `src/asset_ia/product/pilot_preflight.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/e2e/test_parcours_r_hicp_revue_shared_build.py`, matrice 7.1.

Tests : fixture `test_pilot_preflight_public.py`, parcours R. Suite : **892 passed, 1 skipped** (parcours K). Validées : aucune.