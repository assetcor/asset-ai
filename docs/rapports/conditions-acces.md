# Rapport — conditions d'accès dans le paquet

Étape : faire entrer les conditions d'accès lues sur un document dans l'empreinte affichée

Résumé : des conditions d'accès renseignées entrent dans l'empreinte du paquet. L'écran de revue et la citation les montrent. Des conditions absentes ne changent pas l'empreinte. Une décision qui cite l'empreinte d'avant ces conditions est refusée. Le glossaire BCE porte les conditions lues le 17 novembre 2026 sur sa page copyright : seule l'empreinte de la définition change, et l'écran épinglé a été réécrit. L'empreinte de la méthode et celles des six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : des conditions d'accès changent l'empreinte, s'affichent à l'écran et dans la citation ; l'empreinte précédente est périmée. Suite entière : 699 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Conditions d'accès dans l'empreinte, à l'écran et dans la citation : tenu
- Conditions absentes sans effet sur l'empreinte : tenu
- Seule la définition IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : les conditions du glossaire BCE restaient dans le registre des sources sans entrer dans l'empreinte

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
