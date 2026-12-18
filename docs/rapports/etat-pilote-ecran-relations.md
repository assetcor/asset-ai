# Rapport — relations sur l'écran de revue

Étape : montrer les liens au relecteur, sans cocher la checklist

Résumé : chaque fiche de l'écran liste ses relations. La méthode utilise la définition. Les six règles soutiennent la définition. Les cases restent décochées. Aucun taux n'est recopié. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_relations_2026-11-25.html`, `notes/revue_file_relations_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : assertion des relations dans l'écran. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 14 passés.

Critères d'acceptation :

- Relation `uses` visible : tenu
- 56 cases décochées : tenu
- Aucune validation : tenu

Pièges traités : cocher une case ; recopier un taux

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
