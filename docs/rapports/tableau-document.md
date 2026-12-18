# Rapport — tableau d'un document dans le paquet

Étape : faire entrer un tableau lu sur une version de document dans l'empreinte, sans afficher ses cellules

Résumé : les cellules d'un tableau entrent dans l'empreinte du paquet. L'écran de revue et la citation montrent la légende, la page et, s'il est vérifié, ce fait. Les cellules ne sont pas affichées. Un chiffre dans la légende est refusé à l'affichage. L'absence de tableau ne change pas l'empreinte. Une autre cellule, une autre légende ou une vérification la change. Une décision qui cite l'empreinte d'avant ce tableau est refusée. Aucun document du pilote IPCH n'a de tableau. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un tableau change l'empreinte ; une autre cellule la change encore ; la légende et la page sont affichées ; les cellules restent absentes ; un chiffre dans la légende est refusé ; une vérification change l'empreinte ; l'empreinte sans tableau est périmée. Suite entière : 739 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Tableau dans l'empreinte, légende à l'écran et dans la citation : tenu
- Cellules absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du document ne couvre pas le tableau ; les cellules peuvent porter un taux

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
