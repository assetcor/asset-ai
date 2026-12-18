# Rapport — parse stderr gate + smoke parcours_ready

Étape : robustesse tests gate (hint + JSON) et visibilité `parcours_ready` au smoke.

Résumé : helper `tests/pilot_gate_stderr.gate_blocker_from_stderr` ; e2e gate opérateur/bundle alignés ; smoke affiche `E-15 parcours_ready`.

Fichiers : `tests/pilot_gate_stderr.py`, `scripts/pilot_e15_smoke.sh`, `docs/produit/pilot-revue-workflow.md`.

Tests : `test_pilot_gate_stderr.py`, smoke e2e, gate e2e. Validées : aucune.