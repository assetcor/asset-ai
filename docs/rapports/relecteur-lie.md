# Rapport — relecteur lié

Étape : faire entrer le relecteur d'une fiche liée lorsqu'il n'est plus celui de la fiche

Résumé : le relecteur de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il diffère de celui de la fiche. L'écran de revue et la citation le montrent. Un relecteur identique, ou vide, ne change pas le paquet sur ce point. Un autre relecteur le change. Un chiffre dans le relecteur est refusé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce relecteur est refusée. Les deux règles de thème n'ont pas de relecteur et voient celui de la définition. Leurs empreintes changent. Les six autres restent celles de l'écran précédent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_relecteur_lie_2026-11-25.json`.

Tests ajoutés : un relecteur identique laisse le paquet inchangé ; un relecteur différent le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; un autre relecteur le change encore ; un chiffre est refusé ; une valeur qui n'est pas un texte est refusée ; le retour au même relecteur retrouve le paquet précédent ; ce paquet est périmé dès que le relecteur diffère. Suite entière : 800 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Relecteur lié différent dans le paquet, à l'écran et dans la citation : tenu
- Relecteur identique sans effet : tenu
- Chiffre dans le relecteur refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Seules les deux règles de thème changent : tenu
- Aucune validation : tenu

Pièges traités : le relecteur d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec le relecteur de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
