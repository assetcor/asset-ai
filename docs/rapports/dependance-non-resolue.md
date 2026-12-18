# Rapport — dépendance non résolue

Étape : refuser de valider une fiche qui utilise une fiche encore non validée

Résumé : la méthode IPCH utilise la définition. Tant que la définition n'est pas validée, valider la méthode est refusé. La méthode reste en revue. Les règles qui ne font que soutenir la définition ne sont pas concernées. Aucune fiche IPCH n'est validée. L'écran déposé n'est pas modifié.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_revalidation.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : méthode refusée pendant que sa définition est en revue. Séries relues : revalidation, pilote, propagation, AQE, parcours F, dépréciation, limites : 51 passés.

Critères d'acceptation :

- Refus avec « dépendance non résolue » : tenu
- Statut inchangé : tenu
- Aucune validation IPCH : tenu

Pièges traités : valider la méthode avant la définition dont elle dépend

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte de l'écran stable

Questions : aucune

Décisions à documenter (ADR) : aucune
