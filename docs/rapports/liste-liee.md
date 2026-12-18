# Rapport — liste liée

Étape : faire entrer une case cochée de la checklist d'une fiche liée

Résumé : une case cochée sur la checklist de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet. L'écran de revue et la citation nomment la case. Une checklist vide, ou sans revue, ne change pas le paquet sur ce point. Une autre case cochée le change. Une valeur qui n'est pas une checklist, ou une case qui n'est pas un booléen, est refusée. Une case inconnue est refusée. Aucune case à cocher n'est ajoutée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant la case cochée est refusée. Aucune fiche IPCH n'a de case cochée. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans revue, le libellé est absent ; une checklist entièrement vide ne change pas le paquet ; une case cochée le change, à l'écran et dans la citation, sans résoudre la dépendance ; une seconde case le change encore ; le retour au vide retrouve le premier paquet ; une checklist qui n'est pas un dictionnaire est refusée ; une case qui n'est pas un booléen est refusée ; une case inconnue est refusée ; le paquet d'avant la case cochée est périmé. Suite entière : 810 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Case cochée liée dans le paquet, à l'écran et dans la citation : tenu
- Checklist vide sans ce champ : tenu
- Valeur illisible refusée : tenu
- Aucune case à cocher ajoutée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une case cochée sur une fiche liée pouvait changer sans entrer dans le paquet ; le libellé n'ajoute pas de case à cocher

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
