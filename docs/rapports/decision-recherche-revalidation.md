# Rapport — décision de revue et recherche avec file

Étape : renvoyer les files fermées dans la décision de revue ; exposer les alertes ouvertes dans la recherche knowledge

Résumé : le message `knowledge.review.decision` inclut dans la réponse `closed_queue_ids` lorsque la validation ou le rejet ferme des entrées de file ouvertes. Le message `knowledge.search` renvoie les mêmes `revalidation_alerts` que la lecture fiche sur chaque résultat concerné, y compris une fiche encore validée mais expirée en file. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/interface.py`, `contracts/library_validation_result.v1.json`, `tests/test_knowledge_revalidation.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une décision de revue avec file ouverte renvoie les identifiants fermés ; une recherche par message liste les alertes sur une fiche validée en expiration. Suite entière : 834 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- `closed_queue_ids` dans la réponse de décision : tenu
- Alertes dans les résultats de recherche message : tenu
- Schéma `library.validation.result` respecté : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : l'orchestrateur ne voyait pas quelles files étaient closes après validation ; la recherche ne signalait pas les alertes ouvertes sans lecture fiche à part

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune