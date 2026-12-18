# Rapport — parcours T contrats sur `pilot_hicp_checks.sh`

Étape : valider les deux JSON stdout du script checks ; factor `pilot_hicp_indicators_ok`.

Résumé : parcours **T** parse les six JSON de `pilot_hicp_checks.sh` (`parse_pilot_hicp_checks_stdout`). E-15 toujours humain ; aucune décision automatisée.

Fichiers : `scripts/pilot_hicp_checks_run.py`, `src/asset_ia/product/pilot_e15_status.py`, `tests/e2e/test_parcours_t_hicp_checks_contracts.py`, matrice 7.1.

Tests : parcours T, `test_pilot_hicp_checks_run.py`. Validées : aucune.