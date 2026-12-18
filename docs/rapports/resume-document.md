# Rapport — résumé d'un document dans le paquet

Étape : faire entrer le résumé lu sur un document dans l'empreinte affichée

Résumé : le résumé d'un document entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un chiffre dans ce résumé est refusé à l'affichage. Un résumé absent ne change pas l'empreinte. Un autre résumé la change. Une décision qui cite l'empreinte d'avant ce résumé est refusée. Aucun document du pilote IPCH n'a de résumé. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un résumé change l'empreinte ; un autre résumé la change encore ; un chiffre est refusé à l'écran ; l'empreinte sans résumé est périmée. Suite entière : 722 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Résumé dans l'empreinte, à l'écran et dans la citation : tenu
- Résumé absent sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du document couvre le titre et la date, pas le résumé

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
