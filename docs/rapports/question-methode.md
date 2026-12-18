# Rapport — question d'une méthode dans le paquet

Étape : faire entrer la question lue sur une méthode dans l'empreinte affichée

Résumé : la question d'une méthode entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un chiffre dans cette question est refusé à l'affichage. Une question absente ne change pas l'empreinte. Une autre question la change. Une décision qui cite l'empreinte d'avant cette question est refusée. La méthode du pilote porte une question sans chiffre : seule son empreinte change, et l'écran épinglé a été réécrit. La définition et les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une question change l'empreinte ; une autre question la change encore ; un chiffre est refusé à l'écran ; elle s'affiche à l'écran et dans la citation ; l'empreinte sans question est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 711 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Question de la méthode dans l'empreinte, à l'écran et dans la citation : tenu
- Question absente sans effet sur l'empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; la question peut changer sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
