# Rapport — sources sur l'écran de revue

Étape : nommer l'institution de chaque preuve, sans recopier un taux

Résumé : chaque ligne de preuve indique la source lue sur l'objet, puis l'auteur lu sur le document. Eurostat et la BCE apparaissent. Une preuve sans source est marquée « source absente ». Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_sources_2026-11-25.html`, `notes/revue_file_sources_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : la source `crossref` et l'absence d'auteur sont visibles. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 14 passés.

Critères d'acceptation :

- Eurostat et la BCE visibles : tenu
- 56 cases décochées : tenu
- Aucune validation : tenu

Pièges traités : recopier un taux ; cocher une case

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
