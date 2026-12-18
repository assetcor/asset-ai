# Rapport — révision de la définition

Étape : une révision de la définition renvoie la méthode en file, pas les règles qui la soutiennent

Résumé : la méthode utilise la définition. Changer l'énoncé de la définition ouvre une revalidation `dependency_changed` sur la méthode. Les deux restent en revue. La règle de thème qui ne fait que soutenir la définition reste candidate. Aucune fiche n'est validée. L'écran déposé n'est pas modifié.

Fichiers créés ou modifiés : `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : `test_revising_the_definition_requeues_the_method_only`, 1 passé. Série du fichier : 11 passés.

Critères d'acceptation :

- Méthode remise en file : tenu
- Règle de thème non entraînée : tenu
- Aucune validation : tenu

Pièges traités : laisser un échec de cas dégrader le statut d'implémentation pour les tests suivants

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte de l'écran stable

Questions : aucune

Décisions à documenter (ADR) : aucune
