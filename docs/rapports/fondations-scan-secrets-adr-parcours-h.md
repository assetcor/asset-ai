# Rapport — scan secrets stable et ADR parcours H

Étape : supprimer l'aléa sur le scan de secrets du dépôt ; documenter le parcours H en ADR

Résumé : le test `test_repository_has_no_secret_assignment` ignore les `.gitkeep` et répertoires techniques, et continue si un fichier est illisible (sandbox). L'ADR-0021 tranche le parcours H pilote IPCH (matrice 7.1, tâche orchestrateur, skip sans corpus). Les huit empreintes IPCH restent. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `tests/test_foundations.py`, `docs/decisions/ADR-0021-parcours-h-pilote-ipch.md`, `docs/decisions/README.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : aucun. Le scan secrets passe de façon répétée. Suite entière : 850 passés. Validées : aucune.

Critères d'acceptation :

- Plus d'échec intermittent sur `.gitkeep` : tenu
- ADR parcours H publiée : tenu
- Aucune validation pilote : tenu

Pièges traités : la sandbox refusait la lecture de certains fichiers vides et faisait échouer toute la suite

Écarts avec la spécification : aucun (ADR formalise l'écart guide A–F déjà noté en matrice)

Points à vérifier restants : `expires_on` de la fiche datée ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : ADR-0021 livrée