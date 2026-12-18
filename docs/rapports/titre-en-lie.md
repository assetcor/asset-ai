# Rapport — titre anglais lié

Étape : faire entrer le titre anglais d'une fiche liée lorsqu'il n'est plus celui de la fiche

Résumé : le titre anglais de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il diffère de celui de la fiche. L'écran de revue et la citation le montrent. Un titre identique, ou vide, ne change pas le paquet sur ce point. Un autre titre le change. Un chiffre dans le titre est refusé. Une valeur qui n'est pas un texte est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce titre est refusée. Les quatorze relations IPCH relient des titres anglais différents. Les huit empreintes changent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_titre_en_lie_2026-11-25.json`.

Tests ajoutés : un titre identique laisse le paquet inchangé ; un titre différent le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; un autre titre le change encore ; un chiffre est refusé ; une valeur qui n'est pas un texte est refusée ; le retour au même titre retrouve le paquet précédent ; ce paquet est périmé dès que le titre diffère. Les lectures qui comparent la relation entière incluent le titre anglais lorsqu'il diffère. Suite entière : 802 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Titre anglais lié différent dans le paquet, à l'écran et dans la citation : tenu
- Titre identique sans effet : tenu
- Chiffre dans le titre refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH mises à jour : tenu
- Aucune validation : tenu

Pièges traités : le titre anglais d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec le titre français lié ni avec le titre anglais d'origine

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
