# Rapport — parse bundle `pilot_hicp_checks`

Étape : factoriser la lecture des six JSON stdout et aligner gate sur le bundle.

Résumé : `build_pilot_hicp_checks_bundle` / `parse_pilot_hicp_checks_stdout` ; `pilot_hicp_checks_run.py` délègue au build. CLI `pilot_hicp_checks_bundle.py --combined` (contrat homonyme). Gate blocker = 5ᵉ/6ᵉ blocs. Parcours **T**, **O**, **W** utilisent le parseur.

Fichiers : `src/asset_ia/product/pilot_hicp_checks_bundle.py`, `scripts/pilot_hicp_checks_bundle.py`, `contracts/pilot_hicp_checks_bundle.v1.json`, `tests/e2e/test_pilot_hicp_checks_build_deposited.py`.

Tests : unitaires parse ; e2e gate vs checks. Validées : aucune.