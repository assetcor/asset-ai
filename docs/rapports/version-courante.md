# Rapport — version courante d'un document dans le paquet

Étape : faire entrer le libellé de la version courante d'un document lorsqu'elle n'est pas la version citée

Résumé : le libellé de la version courante entre dans l'empreinte du paquet lorsqu'il n'est pas celui de la version citée. L'écran de revue et la citation le montrent à côté du libellé cité. L'identifiant généré de la version reste absent. Une version identique ne change pas l'empreinte. Une version plus récente la change. Une décision qui cite l'empreinte d'avant cette version est refusée. Sur le pilote IPCH, chaque preuve cite la version courante. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la version citée laisse l'empreinte inchangée ; une version v2 la change et s'affiche ; l'identifiant généré reste absent ; l'empreinte sans cette version est périmée. Suite entière : 744 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Libellé courant dans l'empreinte, à l'écran et dans la citation : tenu
- Identifiant généré absent : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « version du document » est le libellé cité, pas la version courante du document

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
