# Rapport — manuel et glossaire repris à la reconstruction

Étape : relier les deux documents déposés, sans stocker le texte BCE

Résumé : le PDF du manuel et sa page produit sont relus par empreinte. Le passage 8.6.3, page 279, est repris. Le glossaire BCE est repris sans texte. Trois liens : le manuel en définition, le passage en calcul, le glossaire en soutien. La méthode AQE est aussi liée. Huit fiches restent candidates. La fiche datée reste bloquée. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_documents_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_manual_and_glossary_are_relinked_without_storing_ecb_text`, 1 passé. Série du fichier : 5 passés.

Critères d'acceptation :

- Trois liens de documents : tenu
- Texte BCE non stocké : tenu
- Aucune validation : tenu

Pièges traités : stocker le glossaire ; changer l'empreinte du PDF

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
