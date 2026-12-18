# Rapport — bundle checks + statut E-15

Étape : intégrer `pilot_e15_status` dans `pilot_hicp_checks.sh` sans troisième rebuild pilote.

Résumé : `pilot_hicp_checks_run.py` appelle `preflight_public` une fois, émet six JSON ; blocs 4–6 via `e15_derived_from_status`. Le shell délègue à ce runner. Pas de `--pristine-deposited` dans checks.

Fichiers : `scripts/pilot_hicp_checks_run.py`, `scripts/pilot_hicp_checks.sh`, `src/asset_ia/product/pilot_e15_status.py`, `tests/e2e/test_parcours_t_hicp_checks_contracts.py`, `tests/test_pilot_hicp_checks_run.py`.

Tests : parcours **T**, **O**, **X**, tests scripts checks. Écart **E-15** inchangé. Validées : aucune.