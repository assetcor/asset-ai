# Rapport — proposant lié

Étape : faire entrer le proposant d'une fiche liée lorsqu'il n'est plus celui de la fiche

Résumé : le proposant de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il diffère de celui de la fiche. L'écran de revue et la citation le montrent. Un proposant identique, ou vide, ne change pas le paquet sur ce point. Un autre proposant le change. Un chiffre dans le proposant est refusé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce proposant est refusée. Les fiches liées du pilote IPCH ont le même proposant. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un proposant identique laisse le paquet inchangé ; un proposant différent le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; un autre proposant le change encore ; un chiffre est refusé ; une valeur qui n'est pas un texte est refusée ; le retour au même proposant retrouve le paquet précédent ; ce paquet est périmé dès que le proposant diffère. Suite entière : 799 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Proposant lié différent dans le paquet, à l'écran et dans la citation : tenu
- Proposant identique sans effet : tenu
- Chiffre dans le proposant refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le proposant d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec le proposant de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
