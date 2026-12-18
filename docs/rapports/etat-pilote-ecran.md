# Rapport — écran de revue

Étape : afficher la file au relecteur, sans cocher la checklist

Résumé : l'écran liste les six fiches en revue puis les deux règles de thème encore candidates. Chaque fiche a sept cases, toutes décochées. La fiche datée n'apparaît pas. Aucun taux n'est recopié. Aucune décision n'est prise. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_2026-11-25.html`, `notes/revue_file_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : assertion de l'écran dans `test_the_pilot_stays_candidate_and_keeps_the_dated_fiche_out`. Série du fichier : 8 passés.

Critères d'acceptation :

- 56 cases décochées : tenu
- Six fiches en revue visibles : tenu
- Aucune validation : tenu

Pièges traités : cocher la checklist ; afficher la fiche datée ; recopier un taux

Écarts avec la spécification : l'écran est un fichier ; il ne décide pas

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
