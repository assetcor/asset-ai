# Rapport — preflight revue pilote et parcours M

Étape : script `pilot_review_preflight.py` ; parcours M alignement orchestrateur / indicateurs / CLI

Résumé : le preflight rebuild le pilote et imprime `in_review`, `review_packets`, `review_journal`, publiable, alignement écran — sans décision. Le parcours M vérifie que ce JSON colle à `collect(…, pilot_corpus_root)` et au parcours surveillance orchestrateur. Aucune écriture corpus déposé dans les tests.

Fichiers créés ou modifiés : `scripts/pilot_review_preflight.py`, `tests/e2e/test_parcours_m_hicp_preflight.py`, `tests/test_scripts_pilot_preflight.py`, `contracts/test_matrix_7_1.v1.json`, `tests/test_p71_matrix.py`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : parcours M ; preflight fixture. Suite entière : 876 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Trois sources alignées sur corpus déposé : tenu (parcours M)
- Empreintes déposées inchangées : tenu
- Pas de décision automatique : tenu

Pièges traités : scripts multiples incohérents

Écarts avec la spécification : aucun

Points à vérifier restants : six décisions journalisées sur corpus réel

Questions : aucune

Décisions à documenter (ADR) : aucune