# Rapport — fiche datée hors file

Étape : signaler le blocage sur l'écran, sans nommer la fiche et sans inventer de date

Résumé : l'écran dit qu'une fiche `parametre_date` reste hors file parce que `expires_on` est absent. Sa clé n'apparaît pas. Aucune date n'est proposée. Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_hors_file_2026-11-25.html`, `notes/revue_file_hors_file_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : la phrase hors file est présente et la clé datée est absente. `tests/test_hicp_pilot.py` : 9 passés.

Critères d'acceptation :

- Blocage visible : tenu
- Clé datée absente de l'écran : tenu
- Aucune validation : tenu

Pièges traités : inventer `expires_on` ; faire entrer la fiche dans la file

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
