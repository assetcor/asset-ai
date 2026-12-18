# Rapport — manuel IPCH dans la bibliothèque

Étape : enregistrer le manuel avec les champs lus sur sa page produit

Résumé : le PDF déposé entre dans la bibliothèque avec le titre, la langue en-GB, le doi 10.2785/055028 et la date de parution 2024-02-28 lus sur la page. Le texte stocké a la même empreinte que le texte déjà déposé. La définition `ck.inflation.hicp_euro_area` reçoit ce document et reste candidate. Le document reste `importe_non_verifie`. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_manual.py`, `tests/test_hicp_manual.py`, `tests/test_hicp_import.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/manuel_bibliotheque_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_manual_keeps_the_date_title_language_and_doi_from_the_page` ; `tests/test_hicp_manual.py` et `tests/test_hicp_import.py`, 6 passés

Critères d'acceptation :

- Date, titre, langue et doi lus sur la page : tenu
- Texte identique au dépôt précédent : tenu
- Fiche restée candidate : tenu

Pièges traités : une date de test à la place de la date de parution

Écarts avec la spécification : la bibliothèque de ce passage est en mémoire ; le constat est le fichier de note

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
