# Rapport — énoncé lié

Étape : faire entrer l'énoncé d'une fiche liée lorsqu'il n'est plus celui de la fiche

Résumé : l'énoncé de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il diffère de celui de la fiche. L'écran de revue et la citation le montrent tel qu'il est écrit. Un énoncé identique, ou vide, ne change pas le paquet sur ce point. Un autre énoncé le change. Une valeur qui n'est pas un texte est refusée. Les années déjà écrites dans les énoncés déposés restent visibles : ce sont le texte de la fiche, pas un résultat. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cet énoncé est refusée. Les quatorze relations IPCH relient des énoncés différents. Les huit empreintes changent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux ni résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_enonce_lie_2026-11-25.json`.

Tests ajoutés : un énoncé identique laisse le paquet inchangé ; un énoncé différent le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; un autre énoncé, année comprise, le change encore ; une valeur qui n'est pas un texte est refusée ; le retour au même énoncé retrouve le paquet précédent ; ce paquet est périmé dès que l'énoncé diffère. Les lectures qui comparent la relation entière incluent l'énoncé lorsqu'il diffère. Suite entière : 803 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Énoncé lié différent dans le paquet, à l'écran et dans la citation : tenu
- Énoncé identique sans effet : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Aucun taux sur l'écran : tenu
- Les huit empreintes IPCH mises à jour : tenu
- Aucune validation : tenu

Pièges traités : l'énoncé d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec l'énoncé de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
