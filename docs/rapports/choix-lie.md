# Rapport — choix lié

Étape : faire entrer le nom de la décision d'une fiche liée lorsqu'il est écrit

Résumé : le nom de la décision de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il est écrit. L'écran de revue et la citation le montrent. Un nom vide, ou sans revue, ne change pas le paquet sur ce point. Un autre nom le change. Un chiffre dans le nom est refusé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce nom est refusée. Aucune fiche IPCH n'a de nom de décision. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans nom, le libellé est absent ; un nom vide ne change pas le paquet ; un nom le change, à l'écran et dans la citation, sans résoudre la dépendance ; un autre nom le change encore ; un chiffre est refusé ; une valeur qui n'est pas un texte est refusée ; le retour à l'absence retrouve le premier paquet ; le paquet d'avant le nom est périmé. Suite entière : 818 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Nom de décision lié dans le paquet, à l'écran et dans la citation : tenu
- Nom vide sans ce champ : tenu
- Chiffre refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : le nom de la décision d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec l'heure de décision liée ni avec la ligne de décision de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
