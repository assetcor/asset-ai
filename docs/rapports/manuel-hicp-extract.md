# Rapport — extracteur PDF et manuel IPCH

Étape : ingérer le manuel déposé

Résumé : l'extracteur ne traite plus un flux binaire comme du texte. Le manuel KS-GQ-24-003 s'ouvre. Son texte extrait ne donne pas de date de publication lisible. Le `LastModified` de page `2024-09-23` n'est pas pris comme date de publication. Le manuel n'est pas ingéré. Aucune fiche n'est validée.

Fichiers créés ou modifiés : `src/asset_ia/akb/library/extract.py`, `tests/test_library_pdf.py`, `docs/produit/vague1-candidates.md`

Tests ajoutés : `test_a_non_text_stream_with_an_open_parenthesis_is_skipped` ; `tests/test_library_pdf.py` et `tests/test_library_ocr.py` : 16 passés

Critères d'acceptation :

- Un flux sans objet texte n'interrompt plus l'extraction : tenu
- Date de publication du manuel lue dans le fichier : non
- Manuel ingéré : non

Pièges traités : échec de l'extracteur sur un PDF institutionnel

Écarts avec la spécification : `published_on` reste obligatoire pour créer un document ; elle n'est pas dans le texte relu

Points à vérifier restants : date de publication du manuel ; `expires_on` de la fiche datée

Questions : quelle est la date de publication à retenir pour KS-GQ-24-003 ?

Décisions à documenter (ADR) : aucune
