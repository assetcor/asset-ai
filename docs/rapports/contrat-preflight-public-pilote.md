# Rapport — contrats JSON preflight / verify pilote IPCH

Étape : valider les sorties CLI revue humaine (invariant 8, sans chiffre libre).

Résumé : `pilot_preflight_public.v1.json` impose la forme de `preflight_public` (scripts preflight, index, verify interne). `pilot_screen_verify.v1.json` impose le résumé de `verify_hicp_deposited_screen.py`. Validation à l’émission ; `knowledge_metrics` reste hors contrat public. Huit empreintes déposées non réécrites ; E-15 inchangé.

Fichiers : `contracts/pilot_preflight_public.v1.json`, `contracts/pilot_screen_verify.v1.json`, `src/asset_ia/product/pilot_preflight.py`, `scripts/verify_hicp_deposited_screen.py`, `tests/test_pilot_preflight_public.py`.

Tests : contrat rejette champ en trop ; rebuild fixture valide le schéma. Suite : **889 passed, 1 skipped** (parcours K). Validées : aucune.