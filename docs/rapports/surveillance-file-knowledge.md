# Rapport — battement surveillance file knowledge

Étape : journaliser le snapshot knowledge et alerter sur file ouverte dans la surveillance planifiée

Résumé : la tâche planifiée `knowledge_revalidation` appelle `run_knowledge_metrics` : snapshot validé, journal `knowledge.metrics.snapshot` avec arriéré de revue et file structurée, battement `task.heartbeat`, et si la file n'est pas vide journal `alert.knowledge_revalidation_open`. `AssetIA.run_knowledge_surveillance` expose ce battement. Aucune expiration n'est déclenchée sans empreintes fournies. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/governance/watch.py`, `src/asset_ia/loop.py`, `tests/test_watch.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une file ouverte produit le journal, l'alerte et un battement à jour. Suite entière : 840 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Journal structuré de la file : tenu
- Alerte si file non vide : tenu
- Battement planifié : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : la surveillance ne voyait pas l'arriéré de revalidation sans lecture manuelle du dépôt

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune