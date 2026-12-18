# Rapport — synchro écart E-15 et chaîne CLI

Étape : refléter l’outillage courant dans `ecarts.json` et ancrer la chaîne opérateur.

Résumé : champ `code` E-15 mis à jour (dated guard, post-dated, hints, vague 1, **1022/5** pytest déc. 2026) ; `PILOT_ECART_SUITE_NOTE` sur `pilot_e15_ecart_code_hint.py` ; `human_closure_check` affiche dashboard si gate 4 ; test `test_ecarts_e15_code_snapshot.py`.

Fichiers : `docs/specs/ecarts.json`, `contracts/pilot_e15_ecart_code_hint.v1.json`, `src/asset_ia/product/pilot_e15_ecart_hint.py`, tests e2e `test_pilot_e15_ecart_code_hint_deposited.py`.

Tests : guard CLI, operator entry gate hint, `test_pilot_e15_ecart_hint` (inclus dans `verify_outillage`). Validées : aucune.