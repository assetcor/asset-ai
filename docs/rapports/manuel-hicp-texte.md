# Rapport — texte du manuel IPCH

Étape : lire le PDF déposé par ses cartes Unicode

Résumé : l'extracteur décode les polices qui portent une carte ToUnicode. Un code absent, une longueur impaire ou une police Identity sans carte est refusé. Le manuel KS-GQ-24-003 est lu et son texte est déposé. La date de parution reste le 2024-02-28 de la page produit. Aucune fiche n'est validée.

Fichiers créés ou modifiés : `src/asset_ia/akb/library/pdf_unicode.py`, `src/asset_ia/akb/library/extract.py`, `tests/test_pdf_unicode.py`, `docs/produit/vague1-candidates.md`, `docs/produit/corpus-manquant.md`. Hors dépôt : `documents/eurostat/KS-GQ-24-003_2026-11-25.txt`, `notes/manuel_texte_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `tests/test_pdf_unicode.py` ; avec `tests/test_library_pdf.py`, 12 passés

Critères d'acceptation :

- Caractère lu depuis la carte : tenu
- Code absent refusé : tenu
- Texte du manuel déposé : tenu
- Fiche validée : non

Pièges traités : flux binaire, tableau qui n'est pas du texte, pile graphique `q`/`Q`, échappements octaux, polices simples déjà en Latin-1

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
