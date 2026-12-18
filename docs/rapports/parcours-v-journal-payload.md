# Rapport — parcours V journal / payload décision

Étape : aligner `journal_status` sur preflight ; schéma `knowledge_review_decision` en CLI.

Résumé : parcours **V** compare `pilot_review_journal_status.py` à `preflight_public["review_journal"]` sur corpus déposé. Le payload de `pilot_review_decision.py` est validé par `knowledge_review_decision.v1.json` et son `packet_hash` épingle la ligne `review_packets`. Aucun append ; E-15 inchangé.

Fichiers : `tests/e2e/test_parcours_v_hicp_journal_preflight.py`, matrice 7.1.

Tests : parcours V. Suite : **898 passed, 1 skipped** (parcours K). Validées : aucune.