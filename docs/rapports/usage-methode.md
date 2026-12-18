# Rapport — cas d'usage d'une méthode dans le paquet

Étape : faire entrer le cas d'usage lu sur une méthode dans l'empreinte affichée

Résumé : le cas d'usage d'une méthode entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un cas d'usage absent ne change pas l'empreinte. Un autre cas d'usage la change. Une décision qui cite l'empreinte d'avant ce cas d'usage est refusée. Le texte déposé nomme la base `2015=100` de l'indice déjà retenu : seule l'empreinte de la méthode change, et l'écran épinglé a été réécrit. Aucun taux n'est affiché. La définition et les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : un cas d'usage change l'empreinte ; un cas d'usage qui nomme la base `2015=100` la change encore et s'affiche ; aucun taux n'est affiché ; l'empreinte sans cas d'usage est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 715 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Cas d'usage dans l'empreinte, à l'écran et dans la citation : tenu
- Cas d'usage absent sans effet sur l'empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; le cas d'usage peut changer sans elle ; la base `2015=100` n'est pas un taux

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
