# Rapport — langue liée

Étape : faire entrer la langue canonique d'une fiche liée lorsqu'elle n'est plus celle de la fiche

Résumé : la langue canonique de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle diffère de celle de la fiche. L'écran de revue et la citation la montrent. Une langue identique, ou vide, ne change pas le paquet sur ce point. Une autre langue le change. Un chiffre dans la langue est refusé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette langue est refusée. Les fiches liées du pilote IPCH ont la même langue canonique. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une langue identique laisse le paquet inchangé ; une langue différente le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; une autre langue le change encore ; un chiffre est refusé ; une valeur qui n'est pas un texte est refusée ; le retour à la même langue retrouve le paquet précédent ; ce paquet est périmé dès que la langue diffère. Suite entière : 791 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Langue liée différente dans le paquet, à l'écran et dans la citation : tenu
- Langue identique sans effet : tenu
- Chiffre dans la langue refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la langue d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la langue de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
