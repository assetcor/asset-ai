# Rapport — vérification post-datée E-15

Étape : enchaînement automatisable après saisie humaine `expires_on` (sans inventer la date).

Résumé : script `pilot_e15_post_dated_verify.sh` ; e2e `test_pilot_e15_post_dated_when_import_ready.py` (même skip que parcours K) ; stderr `operator_hint` sur échec `prepare_decision`.

Fichiers : `scripts/pilot_e15_post_dated_verify.sh`, `scripts/pilot_e15_prepare_decision.py`, tests e2e, `docs/produit/pilot-e15-apres-saisie-datee.md`.

Tests : prepare déposé (hint) ; post-dated skip tant que datée vide. Validées : aucune.