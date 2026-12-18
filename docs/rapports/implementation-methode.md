# Rapport — statut d'implémentation d'une méthode dans le paquet

Étape : faire entrer le statut d'implémentation lu sur une méthode dans l'empreinte affichée

Résumé : le statut d'implémentation d'une méthode entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un chiffre dans ce statut est refusé à l'affichage. Un autre statut change l'empreinte. Une décision qui cite l'empreinte d'avant ce statut est refusée. La méthode du pilote est au statut `verifie` : seule son empreinte change, et l'écran épinglé a été réécrit. La définition et les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : le statut `verifie` entre dans l'empreinte ; le statut `implemente` la change ; un chiffre est refusé à l'écran ; le statut s'affiche à l'écran et dans la citation ; l'empreinte de l'autre statut est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 710 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Statut d'implémentation dans l'empreinte, à l'écran et dans la citation : tenu
- Autre statut, autre empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; le statut d'implémentation peut changer sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
