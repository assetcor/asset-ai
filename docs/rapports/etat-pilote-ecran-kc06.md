# Rapport — seuil de sources sur l'écran

Étape : afficher KC-06 et la date de publication lue, sans statuer

Résumé : chaque fiche indique ses sources en soutien et si KC-06 est atteint. Une preuve de document ou de passage affiche la date lue sur sa version. Le manuel porte le 2024-02-28, le glossaire le 2026-03-09. Les deux règles de thème restent « non atteint ». Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_kc06_2026-11-25.html`, `notes/revue_file_kc06_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : date et seuil sur le paquet de revue. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 14 passés.

Critères d'acceptation :

- KC-06 atteint et non atteint visibles : tenu
- Dates lues, pas inventées : tenu
- 56 cases décochées : tenu

Pièges traités : présenter le seuil comme une validation ; inventer une date

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
