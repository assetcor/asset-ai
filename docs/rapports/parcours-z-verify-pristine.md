# Rapport — parcours Z verify `--pristine-deposited`

Étape : exposer les invariants dépôt via `verify_hicp_deposited_screen.py` (opt-in).

Résumé : le flag `--pristine-deposited` appelle `check_deposited_pilot_invariants` après l’alignement d’empreintes. **Non** inclus dans `pilot_hicp_checks.sh` : après append journal, utiliser verify sans ce flag. Parcours **Z** sur corpus déposé propre. E-15 inchangé.

Fichiers : `scripts/verify_hicp_deposited_screen.py`, `tests/e2e/test_parcours_z_hicp_verify_pristine.py`, matrice 7.1.

Tests : parcours Z. Suite : **903 passed, 1 skipped** (parcours K). Validées : aucune.