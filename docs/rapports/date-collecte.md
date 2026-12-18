# Rapport — date de collecte dans le paquet

Étape : faire entrer la date de collecte de la version citée dans l'empreinte affichée

Résumé : la date de collecte d'un document ou d'un passage entre dans l'empreinte du paquet. Elle est stockée en UTC et affichée à l'heure de Paris, à l'écran et dans la citation. Une collecte absente ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette date est refusée. Les documents du pilote ont été collectés à l'horloge figée du 25 novembre 2026, 9 h UTC : six empreintes changent (la méthode, la définition et les quatre règles de lecture). Les deux règles de thème, sans document de bibliothèque, ne changent pas. L'écran épinglé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une collecte au 17 novembre 2026, 21 h UTC, s'affiche à 22 h heure de Paris, change l'empreinte et se cite ; l'empreinte précédente est périmée. Suite entière : 698 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Date de collecte dans l'empreinte, à l'écran à l'heure de Paris et dans la citation : tenu
- Collecte absente sans effet sur l'empreinte : tenu
- Six empreintes IPCH changent, deux règles de thème non : tenu
- Aucune validation : tenu

Pièges traités : afficher l'heure UTC brute au lieu de l'heure de Paris

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
