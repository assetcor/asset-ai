# Rapport — hits fédérés dans le cadrage recherche

Étape : renvoyer les résultats de recherche fédérée dans le cadrage du parcours recherche (parcours C)

Résumé : lorsque l'orchestrateur cadrage une tâche `research`, la réponse `orchestrator.task.status` inclut `results`, les hits fédérés déjà filtrés par droits, avec `revalidation_alerts` lorsque la file est ouverte. La décision reste `investigation` ; les avertissements globaux sont inchangés. Le schéma de statut de tâche accepte ce tableau. La réponse est validée avant retour. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/orchestrator.py`, `contracts/orchestrator_task_status.v1.json`, `tests/test_orchestrator.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une tâche parcours C avec fiche validée en expiration expose les alertes dans `results`. Suite entière : 837 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- `results` présent dans le cadrage recherche : tenu
- Alertes structurées dans les hits : tenu
- Schéma orchestrateur respecté : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : l'investigation ne recevait que des avertissements agrégés, sans liste de fiches ni empreintes de file

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune