# Rapport — E-15 et matrice 7.1

Étape : éviter régression `test_p71_matrix` après extensions E-15.

Résumé : les e2e E-15 (post-datée, dated guard CLI, post_dated_verify) ne sont **pas** des ids `parcours-*` dans `test_matrix_7_1.v1.json`. Ils sont listés dans `pilot-revue-workflow.md` (table suppléments). Suite complète : **954 passed, 4 skipped**.

Fichiers : `contracts/test_matrix_7_1.v1.json`, `docs/produit/pilot-revue-workflow.md`, README.

Tests : `test_p71_matrix`. Validées : aucune.