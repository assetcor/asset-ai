# Rapport — titre anglais lié d'origine

Étape : faire entrer un titre anglais d'origine sur une fiche liée

Résumé : un titre anglais qui n'est pas une traduction, sur la fiche à l'autre bout d'une relation, entre dans l'empreinte du paquet. L'écran de revue et la citation le signalent. Un titre qui est une traduction, ou sans état, ne change pas le paquet sur ce point. Un état qui n'est pas un booléen est refusé. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cet état est refusée. Les titres anglais liés du pilote IPCH sont des traductions. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une traduction du titre laisse le paquet inchangé ; un titre d'origine le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; un état illisible est refusé ; le retour à une traduction retrouve le paquet précédent ; ce paquet est périmé dès que le titre anglais lié est d'origine. Suite entière : 789 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Titre anglais lié d'origine dans le paquet, à l'écran et dans la citation : tenu
- Traduction sans effet : tenu
- État illisible refusé : tenu
- Dépendance non résolue conservée : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le titre anglais d'une fiche liée pouvait cesser d'être une traduction sans entrer dans le paquet ; le libellé ne se confond pas avec celui de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
