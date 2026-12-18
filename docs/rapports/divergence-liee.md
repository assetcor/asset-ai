# Rapport — divergence liée

Étape : faire entrer une divergence d'une fiche liée lorsqu'elle est posée

Résumé : une divergence de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle est posée. L'écran de revue et la citation montrent la relation et les deux documents. L'identifiant généré de la divergence entre dans l'empreinte, mais il n'est pas affiché. Une liste vide ne change pas le paquet sur ce point. Une autre divergence le change. Un autre identifiant, pour la même relation, le change aussi. Une valeur qui n'est pas une liste, ou un identifiant qui n'est pas un texte, est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette divergence est refusée. Aucune fiche IPCH n'a de divergence. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans divergence, le libellé est absent ; une liste vide ne change pas le paquet ; une divergence le change, à l'écran et dans la citation, sans l'identifiant généré et sans résoudre la dépendance ; un autre identifiant change le paquet sans apparaître ; une seconde divergence apparaît dans l'ordre trié ; le retour au vide retrouve le premier paquet ; une valeur qui n'est pas une liste est refusée ; un identifiant qui n'est pas un texte est refusé ; le paquet d'avant la divergence est périmé. Suite entière : 811 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Divergence liée dans le paquet, à l'écran et dans la citation : tenu
- Identifiant généré hors de l'écran : tenu
- Liste vide sans ce champ : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une divergence d'une fiche liée pouvait changer sans entrer dans le paquet ; l'identifiant généré n'est pas affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
