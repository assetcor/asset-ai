# Rapport — auteurs lus sur le lien de preuve

Étape : recopier l'auteur déjà écrit sur la page

Résumé : `og:book:author` de la page du manuel vaut Eurostat. Le document et son passage portent cet auteur. Le glossaire porte European Central Bank, lu dans la balise auteur de sa page. Une série et une méthode AQE n'ont pas d'auteur : la liste reste vide. Deux auteurs d'une même source ne comptent pas pour deux sources. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_manual.py`, `src/asset_ia/akb/knowledge/store.py`, `tests/test_hicp_manual.py`, `tests/test_hicp_import.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/auteurs_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : les tests du manuel et de l'import vérifient les auteurs. 11 passés avec KC-06.

Critères d'acceptation :

- Auteur lu sur la page, pas saisi : tenu
- Lien de preuve qui reprend cette liste : tenu
- Fiches restées candidates : tenu

Pièges traités : compter deux auteurs Eurostat comme deux sources

Écarts avec la spécification : l'indépendance des personnes au sein d'une même institution n'est pas une seconde source

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
