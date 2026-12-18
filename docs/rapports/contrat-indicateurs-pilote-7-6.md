# Rapport — contrats indicateurs et journal pilote IPCH

Étape : valider `pilot_hicp` (7.6) et `journal_summary` ; parcours **Q**.

Résumé : `pilot_hicp_indicators.v1.json` impose le bloc `pilot_hicp` (branche `ok` ou erreur typée), avec `e15_status` validé à l’émission par `pilot_e15_status.v1.json`. Parcours **Q** aligne revue partagée et E-15 sur `preflight_public`. E-15 inchangé ; pas de fiche validée.

Fichiers : `contracts/pilot_hicp_indicators.v1.json`, `contracts/pilot_review_journal_summary.v1.json`, `src/asset_ia/ops/indicators.py`, `src/asset_ia/product/pilot_review_journal.py`, `tests/e2e/test_parcours_q_hicp_indicators_preflight.py`, matrice 7.1.

Tests : parcours L/Q, `test_p76_indicators.py`. Suite : **891 passed, 1 skipped** (parcours K). Validées : aucune.