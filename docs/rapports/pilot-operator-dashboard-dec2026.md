# Rapport — tableau de bord opérateur (E-15 + vague 1)

Étape : entrée unique après outillage hints datée / SD et snapshot vague 1.

Résumé : `operator_dashboard_payload` assemble `operator_e15_snapshot` et `operator_vague1_snapshot` ; champ **`dashboard_attention`** (tags vague 1 + `e15_playbook:<phase>`). CLI `pilot_operator_dashboard.py`, shell `pilot_operator_dashboard.sh`. Lexique : `docs/produit/vague1-human-attention.md`.

Fichiers : `src/asset_ia/product/pilot_operator_dashboard.py`, `contracts/pilot_operator_dashboard.v1.json`, `scripts/pilot_operator_dashboard.py`, `scripts/pilot_operator_dashboard.sh`.

Tests : `test_pilot_operator_dashboard_attention.py`, `test_scripts_pilot_operator_dashboard.py`, `test_pilot_operator_dashboard_deposited.py` (e2e + shell). Validées : aucune (revue humaine).

Questions : trancher ADR-0024 ; journal E-15 ; renouvellement `expires_on` si alerte.