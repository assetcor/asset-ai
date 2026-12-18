# Rapport — matrice 7.1 parcours H pilote IPCH

Étape : enregistrer le parcours e2e surveillance pilote dans la matrice Guide 7.1

Résumé : `parcours-H` pointe vers `tests/e2e/test_parcours_hicp_surveillance.py`, avec note de skip si le corpus déposé est absent. La ligne « Bout en bout » mentionne le parcours H pilote IPCH. `test_p71_matrix` attend désormais les parcours A–F et H. Les huit empreintes IPCH restent. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `contracts/test_matrix_7_1.v1.json`, `tests/test_p71_matrix.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : aucun (enregistrement matrice). `tests/test_p71_matrix.py` et l'e2e H restent verts quand le corpus est présent. Suite entière : 850 passés hors aléa intermittent sur `test_foundations`. Validées : aucune.

Critères d'acceptation :

- Id parcours-H dans la matrice : tenu
- Fichier e2e référencé : tenu
- Honnêteté skip corpus documentée : tenu
- Aucune validation pilote : tenu

Pièges traités : le parcours e2e existait hors matrice 7.1

Écarts avec la spécification : parcours H hors liste A–F du guide Word (produit V1, déclaré en note matrice)

Points à vérifier restants : `expires_on` de la fiche datée ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune si l'écart guide A–F est accepté comme pilote produit