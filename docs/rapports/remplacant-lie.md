# Rapport — remplaçant lié

Étape : faire entrer le remplaçant d'une fiche liée lorsqu'il est nommé

Résumé : le remplaçant de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il est nommé. L'écran de revue et la citation le montrent. Un remplaçant vide ne change pas le paquet sur ce point. Un autre remplaçant le change. Un identifiant qui contient des chiffres reste lisible, parce que c'est une clé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce remplaçant est refusée. Aucune fiche IPCH n'a de remplaçant. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans remplaçant, le libellé est absent ; un remplaçant vide ne change pas le paquet ; un remplaçant le change, à l'écran et dans la citation, sans résoudre la dépendance ; un autre remplaçant le change encore et reste lisible ; une valeur qui n'est pas un texte est refusée ; le retour à l'absence retrouve le premier paquet ; le paquet d'avant le remplaçant est périmé. Suite entière : 815 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Remplaçant lié dans le paquet, à l'écran et dans la citation : tenu
- Remplaçant vide sans ce champ : tenu
- Identifiant chiffré lisible : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : le remplaçant d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne de remplacement de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
