# Rapport — ordre de la file de revue

Étape : garder les fiches en revue avant les candidates, et refuser un chiffre dans une note

Résumé : l'ordre lu sur le corpus est : les quatre règles critiques en revue, puis la méthode, puis la définition, puis les deux règles de thème encore candidates. Une note d'écran qui contient un chiffre est refusée. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_ordre_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_a_review_note_with_a_figure_is_refused`, et l'ordre dans le pilote sans corpus. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 15 passés.

Critères d'acceptation :

- Revue avant candidate : tenu
- Note chiffrée refusée : tenu
- Aucune validation : tenu

Pièges traités : glisser un taux dans une note d'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
