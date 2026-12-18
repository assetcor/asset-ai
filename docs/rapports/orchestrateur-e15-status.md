# Rapport — `e15_status` dans la coverage orchestrateur

Étape : aligner `hicp_surveillance` sur le même bloc E-15 que les CLI, sans rebuild supplémentaire.

Résumé : `preflight_public_from_build(status, shared)` factorise la vue publique déjà produite par le rebuild orchestrateur. `orchestrator_hicp_surveillance` expose `coverage.e15_status`, `human_actions`, `e15_progress`, `next_action` (contrats homonymes aux CLI). Parcours **H** et **P** ancrent sur corpus déposé ; voir aussi triangulation **W** et 6ᵉ JSON de checks.

Fichiers : `src/asset_ia/product/pilot_preflight.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/e2e/test_parcours_p_hicp_orchestrator_preflight.py`, `tests/e2e/test_parcours_hicp_surveillance.py`.

Tests : parcours **P** (`e15_status` = CLI autonome), parcours **H** (contrat + `human_blockers_remaining`). Validées : aucune.