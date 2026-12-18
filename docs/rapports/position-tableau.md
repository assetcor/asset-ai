# Rapport — position d'un tableau

Étape : faire entrer la position d'un tableau dans le paquet

Résumé : la position d'un tableau entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Une position nulle ou absente ne change pas l'empreinte. Une autre position la change. Les cellules ne sont pas affichées. L'identifiant généré du tableau n'est pas affiché. Une décision qui cite l'empreinte d'avant ce changement est refusée. La même règle vaut pour les tableaux de la version courante. Aucun document du pilote IPCH n'a de tableau. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/library/store.py`, `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la position enregistrée apparaît à l'écran et dans la citation ; une position nulle sort du paquet ; une autre position le change ; les cellules et l'identifiant généré restent absents ; le retour à la position d'origine retrouve l'empreinte précédente ; cette empreinte est périmée dès que la position change. Suite entière : 763 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Position du tableau dans le paquet, à l'écran et dans la citation : tenu
- Position nulle sans effet sur l'empreinte : tenu
- Cellules absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la position servait seulement à fabriquer l'identifiant et n'était pas conservée ; les cellules restent hors de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
