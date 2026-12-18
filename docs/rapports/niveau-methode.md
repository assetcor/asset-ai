# Rapport — niveau de catalogue d'une méthode dans le paquet

Étape : faire entrer le niveau de catalogue lu sur une méthode dans l'empreinte affichée

Résumé : le niveau de catalogue d'une méthode entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent, chiffres compris, parce que c'est un code. Il est affiché à part du niveau de la fiche. Un autre niveau change l'empreinte. Une décision qui cite l'empreinte d'avant ce niveau est refusée. Une preuve qui n'est pas une méthode ne porte pas ce niveau. La méthode du pilote est au niveau `N1` : seule son empreinte change, et l'écran épinglé a été réécrit. La définition et les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : le niveau `N2` change l'empreinte ; le niveau `N3` la change encore ; le code s'affiche à l'écran et dans la citation ; une preuve documentaire n'a pas de niveau de catalogue ; l'empreinte de l'autre niveau est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 714 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Niveau de catalogue dans l'empreinte, à l'écran et dans la citation : tenu
- Autre niveau, autre empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; le niveau de catalogue est distinct du niveau de la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
