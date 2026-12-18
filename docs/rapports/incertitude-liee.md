# Rapport — incertitude liée

Étape : faire entrer les incertitudes d'une fiche liée lorsqu'elles sont posées

Résumé : les incertitudes de la fiche à l'autre bout d'une relation entrent dans l'empreinte du paquet lorsqu'elles sont posées. L'écran de revue et la citation les montrent. Un texte vide ne change pas le paquet sur ce point. Un autre texte le change. Un chiffre dans le texte est refusé. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce texte est refusée. Les fiches liées du pilote IPCH n'ont pas d'incertitude écrite. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un texte vide laisse le paquet inchangé ; un texte posé le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; un autre texte le change encore ; un chiffre est refusé ; le retour à un texte vide retrouve le paquet précédent ; ce paquet est périmé dès que le texte est posé. Suite entière : 793 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Incertitude liée dans le paquet, à l'écran et dans la citation : tenu
- Texte vide sans effet : tenu
- Chiffre dans le texte refusé : tenu
- Dépendance non résolue conservée : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : les incertitudes d'une fiche liée pouvaient être posées sans entrer dans le paquet ; le libellé ne se confond pas avec les incertitudes de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
