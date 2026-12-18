# Rapport — niveau lié

Étape : faire entrer le niveau de validation d'une fiche liée lorsqu'il n'est plus celui de la fiche

Résumé : le niveau de validation de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il diffère de celui de la fiche lue. L'écran de revue et la citation le montrent. Un niveau identique ne change pas le paquet sur ce point. Un autre niveau le change. Un niveau qui contient un chiffre est refusé. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les huit fiches du pilote IPCH changent, parce que la définition, la méthode et les règles n'ont pas le même niveau. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_niveau_lie_2026-11-25.json`.

Tests ajoutés : un niveau différent apparaît à l'écran et dans la citation ; un niveau identique sort du paquet ; un chiffre dans le niveau est refusé ; un autre niveau le change encore ; le retour au niveau d'origine retrouve le paquet ; ce paquet est périmé. Suite entière : 785 passés. Le corpus réel est aligné sur le nouvel écran. Validées : aucune.

Critères d'acceptation :

- Niveau lié différent dans le paquet, à l'écran et dans la citation : tenu
- Niveau identique sans effet : tenu
- Chiffre dans le niveau refusé : tenu
- Écran IPCH réécrit sur les huit empreintes : tenu
- Aucune validation : tenu
- Aucun résultat chiffré affiché : tenu

Pièges traités : le niveau de la fiche liée pouvait s'écarter de celui de la fiche sans entrer dans le paquet ; le libellé ne se confond pas avec le niveau de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
