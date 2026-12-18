# Rapport — bibliographie d'un document dans le paquet

Étape : faire entrer la bibliographie lue sur une version de document dans l'empreinte affichée

Résumé : la bibliographie d'un document entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, années comprises, parce que ce sont des identifiants de publication. Une bibliographie absente ne change pas l'empreinte. Une autre référence la change. Une décision qui cite l'empreinte d'avant cette bibliographie est refusée. Aucun document du pilote IPCH n'a de bibliographie déposée. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une référence change l'empreinte ; une seconde référence, avec une année, la change encore ; aucun taux n'est affiché ; l'empreinte sans bibliographie est périmée. Suite entière : 724 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Bibliographie dans l'empreinte, à l'écran et dans la citation : tenu
- Bibliographie absente sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du document couvre le titre et la date, pas la bibliographie

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
