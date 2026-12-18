# Rapport — indicateurs 7.6 pilote IPCH

Étape : exposer l'état du pilote dans le domaine connaissance des indicateurs Guide 7.6

Résumé : `collect(system, pilot_corpus_root=…)` appelle `preflight` et ajoute `pilot_hicp` : publiable, alignement écran, `in_review_count`, `review_packets`, `review_journal`, `review_journal_hints`, file de revalidation, fiche datée bloquée. Sans `pilot_corpus_root`, le bloc est absent. Le parcours surveillance orchestrateur expose les mêmes champs journal. Aucune fiche pilote validée.

Fichiers créés ou modifiés : `src/asset_ia/ops/indicators.py`, `src/asset_ia/product/pilot_preflight.py`, `tests/test_p76_indicators.py`, rapports et workflow pilote connexes.

Tests : `test_p76_indicators.py` ; collect après append journal ; parcours **Q** ; `pilot_hicp_indicators.v1.json`. Dernière suite connue : **891 passed, 1 skipped**. Validées : aucune.

Critères d'acceptation :

- Opt-in explicite : tenu
- Métriques sans taux inventé : tenu
- Snapshot validé : tenu
- Hints journal sans décision automatique : tenu

Points à vérifier restants : `expires_on` ; six décisions humaines journalisées

Questions : aucune

Décisions à documenter (ADR) : aucune (extension documentée, pas de 8e domaine)