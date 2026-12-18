# Rapport — glossaire BCE

Étape : relier le glossaire déposé sans en stocker le texte

Résumé : la page déposée porte `article:published_time` = 2026-03-09. Le champ `explainerDate` (1 January 1970) n'est pas une date de parution. Le glossaire entre dans la bibliothèque avec le titre, la langue et l'URL lus sur la page. La licence BCE est `public_protege`, donc le texte n'est pas stocké. La définition le reçoit avec le rôle `soutient` et reste candidate. Aucune fiche n'est validée.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_glossary.py`, `src/asset_ia/product/hicp_import.py`, `tests/test_hicp_glossary.py`, `tests/test_hicp_import.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/glossaire_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `tests/test_hicp_glossary.py` ; avec les tests du manuel et de l'import, 8 passés

Critères d'acceptation :

- Date lue dans `article:published_time` : tenu
- Placeholder 1970 refusé : tenu
- Texte non stocké : tenu
- Fiche restée candidate : tenu

Pièges traités : `explainerDate` à la date epoch

Écarts avec la spécification : `doc_type` n'est pas sur la page ; la classe retenue est `document_officiel`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
