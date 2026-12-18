# Rapport — limites d'une méthode dans le paquet

Étape : faire entrer les limites lues sur une méthode dans l'empreinte affichée

Résumé : les limites d'une méthode entrent dans l'empreinte du paquet. L'écran de revue et la citation les montrent. Une limite absente ne change pas l'empreinte. Une autre limite la change. Une décision qui cite l'empreinte d'avant ces limites est refusée. La limite déposée nomme les équations du manuel et ne porte pas de taux : seule l'empreinte de la méthode change, et l'écran épinglé a été réécrit. La définition et les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une limite change l'empreinte ; une seconde limite la change encore ; elles s'affichent à l'écran et dans la citation ; aucun taux n'est affiché ; l'empreinte sans limite est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 716 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Limites de la méthode dans l'empreinte, à l'écran et dans la citation : tenu
- Limite absente sans effet sur l'empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; les limites peuvent changer sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
