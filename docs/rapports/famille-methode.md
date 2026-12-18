# Rapport — famille d'une méthode dans le paquet

Étape : faire entrer la famille lue sur une méthode dans l'empreinte affichée

Résumé : la famille d'une méthode entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, chiffres compris, parce que c'est un code. Une autre famille change l'empreinte. Une décision qui cite l'empreinte d'avant cette famille est refusée. Une preuve qui n'est pas une méthode ne porte pas de famille. La méthode du pilote est de la famille `f14` : seule son empreinte change, et l'écran épinglé a été réécrit. La définition et les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : la famille `f14` change l'empreinte ; la famille `f99` la change encore ; le code s'affiche à l'écran et dans la citation ; une preuve documentaire n'a pas de famille ; l'empreinte de l'autre famille est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 713 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Famille de la méthode dans l'empreinte, à l'écran et dans la citation : tenu
- Autre famille, autre empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; la famille peut changer sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
