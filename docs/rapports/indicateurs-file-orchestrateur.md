# Rapport — indicateurs de file et validation orchestrateur

Étape : lister la file ouverte dans les indicateurs knowledge et le rebuild pilote ; valider toutes les réponses orchestrateur

Résumé : le snapshot knowledge expose `revalidation_queue`, la liste structurée des entrées ouvertes (clé, file, déclencheur, empreinte), en complément du compteur `revalidation_open`. Le rebuild pilote IPCH inclut ces indicateurs dans `knowledge_metrics` sans valider de fiche. Les réponses des parcours concept, compute et recherche passent par `orchestrator.task.status` validé avant retour ; le parcours concept indisponible renvoie aussi les hits fédérés. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/metrics.py`, `src/asset_ia/orchestrator.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_metrics.py`, `tests/test_orchestrator.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le snapshot liste une entrée ouverte ; le pilote expose `knowledge_metrics` ; le parcours A valide le schéma de statut. Suite entière : 838 passés hors aléa intermittent sur `test_foundations` et `test_repository_has_no_secret_assignment`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- File structurée dans les indicateurs : tenu
- Métriques dans le statut pilote : tenu
- Validation schéma orchestrateur : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : la file n'était visible qu'en compteur ou en lisant fiche par fiche ; les réponses orchestrateur n'étaient pas toutes contrôlées par schéma

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune