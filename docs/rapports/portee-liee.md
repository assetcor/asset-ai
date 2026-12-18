# Rapport — portée liée

Étape : faire entrer la portée d'une fiche liée lorsqu'elle est posée

Résumé : la portée de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle est posée. L'écran de revue et la citation la montrent. Une valeur vide est omise. Une portée vide ne change pas le paquet sur ce point. Une autre portée le change. Un chiffre dans la portée est refusé. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette portée est refusée. Les fiches liées du pilote IPCH n'ont pas de portée. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une portée vide laisse le paquet inchangé ; une portée posée le change et apparaît à l'écran et dans la citation, sans la valeur vide et sans résoudre la dépendance ; une autre portée le change encore ; un chiffre est refusé ; le retour à une portée vide retrouve le paquet précédent ; ce paquet est périmé dès que la portée est posée. Suite entière : 792 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Portée liée dans le paquet, à l'écran et dans la citation : tenu
- Valeur vide omise : tenu
- Portée vide sans effet : tenu
- Chiffre dans la portée refusé : tenu
- Dépendance non résolue conservée : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la portée d'une fiche liée pouvait être posée sans entrer dans le paquet ; le libellé ne se confond pas avec la portée de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
