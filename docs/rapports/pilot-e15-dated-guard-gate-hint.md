# Rapport — garde datée CLI et hint gate

Étape : exposer `parcours_ready` sans corpus ; hint playbook sur gate code 4.

Résumé : `pilot_e15_dated_parcours_guard` + contrat ; `post_dated_verify` consomme la garde ; gate stderr `operator_hint` avant `gate_blocker` JSON.

Fichiers : `src/asset_ia/product/pilot_e15_dated_parcours_guard.py`, scripts, `corpus-manquant.md`, ADR-0023.

Tests : unit garde, e2e gate déposé (hint). Validées : aucune.