# Rapport — décision liée

Étape : faire entrer l'heure de décision d'une fiche liée lorsqu'elle est posée

Résumé : l'heure de décision de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle est posée. L'écran de revue et la citation la montrent à l'heure de Paris. L'heure UTC stockée ne s'affiche pas. Une heure absente, ou sans revue, ne change pas le paquet sur ce point. Une autre heure le change. Une valeur qui n'est pas une date est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette heure est refusée. Aucune fiche IPCH n'a d'heure de décision. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans heure, le libellé est absent ; une heure vide ne change pas le paquet ; une heure le change, à l'écran à l'heure de Paris et dans la citation, sans l'heure UTC et sans résoudre la dépendance ; une autre heure le change encore ; une valeur qui n'est pas un texte est refusée ; un texte qui n'est pas une date est refusé ; le retour à l'absence retrouve le premier paquet ; le paquet d'avant l'heure est périmé. Suite entière : 817 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Heure de décision liée dans le paquet, à l'écran en heure de Paris et dans la citation : tenu
- Heure UTC absente de l'écran : tenu
- Heure absente sans ce champ : tenu
- Date illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : l'heure de décision d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne de décision de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
