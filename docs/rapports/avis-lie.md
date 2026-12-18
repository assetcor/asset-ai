# Rapport — avis lié

Étape : faire entrer l'avis divergent d'une fiche liée lorsqu'il est écrit

Résumé : l'avis divergent de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il est écrit. L'écran de revue et la citation le montrent. Un avis vide, ou sans revue, ne change pas le paquet sur ce point. Un autre avis le change. Un chiffre dans l'avis est refusé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cet avis est refusée. Aucune fiche IPCH n'a d'avis divergent. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans avis, le libellé est absent ; un avis vide ne change pas le paquet ; un avis le change, à l'écran et dans la citation, sans résoudre la dépendance ; un autre avis le change encore ; un chiffre est refusé ; une valeur qui n'est pas un texte est refusée ; le retour à l'absence retrouve le premier paquet ; le paquet d'avant l'avis est périmé. Suite entière : 816 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Avis lié dans le paquet, à l'écran et dans la citation : tenu
- Avis vide sans ce champ : tenu
- Chiffre refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : l'avis divergent d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne d'avis de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
