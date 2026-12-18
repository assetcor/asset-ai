# Rapport — rejeu sur l'écran de revue

Étape : dire au relecteur que le cas a été rejoué, sans le chiffre

Résumé : la fiche de méthode indique que son cas de référence a été rejoué, qu'il passe, et que l'exécution reste marquée non validée. La phrase ne contient aucun chiffre. Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_rejeu_2026-11-25.html`, `notes/revue_file_rejeu_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : la phrase de rejeu est sur l'écran, le résultat du cas n'y est pas. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 14 passés.

Critères d'acceptation :

- Phrase de rejeu sans chiffre : tenu
- Résultat du cas absent : tenu
- 56 cases décochées : tenu

Pièges traités : recopier le résultat ; présenter l'exécution comme validée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
