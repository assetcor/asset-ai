# Rapport — parcours U preflight `--strict` CLI

Étape : preflight strict sur corpus déposé propre ; garde-fou append CLI `valider`.

Résumé : parcours **U** vérifie code 0, contrat `pilot_preflight_public`, empreintes paquets = `SCREEN_DIGESTS`, `stale_item_ids` vide. Test script : `pilot_review_journal_append.py` refuse un message catalogue `valider` même après `accept()`. E-15 inchangé.

Fichiers : `tests/e2e/test_parcours_u_hicp_preflight_strict_cli.py`, `tests/test_scripts_pilot_journal_append_cli.py`, `docs/rapports/pilote-ipch-bloc-outillage.md`, matrice 7.1.

Tests : parcours U + script append. Suite : **896 passed, 1 skipped** (parcours K). Validées : aucune.