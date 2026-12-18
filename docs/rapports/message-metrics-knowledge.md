# Rapport — message knowledge.metrics

Étape : exposer le snapshot knowledge par un message typé entre agents

Résumé : le message `knowledge.metrics` (payload vide, déclaré hors tableau 6.3) renvoie `knowledge.metrics.result`, validé par `knowledge_snapshot.v1.json`. Les émetteurs autorisés sont investigation, orchestrateur, validation et surveillance. Le circuit `AssetIA` achemine ce type comme les autres messages knowledge. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `contracts/knowledge_metrics.v1.json`, `contracts/message_types.v1.json`, `contracts/message_payloads.v1.json`, `contracts/message_guide_63.v1.json`, `src/asset_ia/akb/knowledge/interface.py`, `src/asset_ia/loop.py`, `tests/test_p63_catalog.py`, `tests/test_knowledge_metrics.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le catalogue 6.3 déclare les deux types ; un message avec file ouverte renvoie le snapshot validé. Suite entière : 839 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Message et réponse dans le catalogue : tenu
- Snapshot validé en réponse : tenu
- Routage loop : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : les agents ne pouvaient lire les indicateurs et la file que via code interne ou le rebuild pilote

Écarts avec la spécification : type déclaré en extra hors tableau Word 6.3 (comme investigation)

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune