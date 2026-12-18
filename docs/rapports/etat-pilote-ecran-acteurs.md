# Rapport — limites et acteurs sur l'écran

Étape : montrer les limites, le proposant et le relecteur, sans statuer

Résumé : chaque fiche affiche ses limites. Le proposant est l'investigation. Le relecteur des six fiches en revue est `validation`. Les deux règles de thème n'ont pas de relecteur désigné. Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_acteurs_2026-11-25.html`, `notes/revue_file_acteurs_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : limites, proposant et relecteur sur l'écran. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 14 passés.

Critères d'acceptation :

- Limites de la méthode visibles : tenu
- Relecteur distinct du proposant : tenu
- 56 cases décochées : tenu

Pièges traités : faire statuer le proposant ; cocher une case

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
