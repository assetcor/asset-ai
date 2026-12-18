# Rapport — message knowledge.surveillance.tick

Étape : déclencher le battement surveillance knowledge par message typé

Résumé : le message `knowledge.surveillance.tick` (payload vide, extra hors tableau 6.3) exécute le même enchaînement que `Watch.run_knowledge_metrics` : scan d'expiration avec empreintes du paquet de revue, snapshot journalisé, alerte si file ouverte, battement `knowledge_revalidation`. La réponse `knowledge.surveillance.tick.result` reprend le snapshot validé par `knowledge_snapshot.v1.json`. Seuls l'orchestrateur et la surveillance peuvent l'émettre ; `knowledge.metrics` reste une lecture sans effet de bord. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `contracts/knowledge_surveillance_tick.v1.json`, `contracts/message_types.v1.json`, `contracts/message_payloads.v1.json`, `contracts/message_guide_63.v1.json`, `src/asset_ia/akb/knowledge/interface.py`, `src/asset_ia/loop.py`, `tests/test_knowledge_surveillance_message.py`, `tests/test_p63_catalog.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le tick journalise une expiration et renvoie le snapshot ; l'investigation est refusée ; le circuit `AssetIA` achemine le type. Suite entière : 846 passés hors aléa intermittent sur `test_foundations`. Le corpus réel reste ALL_SAME sur rebuild. Validées : aucune.

Critères d'acceptation :

- Message et réponse dans le catalogue : tenu
- Effets de surveillance (journal, expiration, heartbeat) : tenu
- Émetteurs restreints : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : seul `knowledge.metrics` permettait de lire la file sans déclencher le battement planifié

Écarts avec la spécification : type déclaré en extra hors tableau Word 6.3 (comme investigation)

Points à vérifier restants : `expires_on` de la fiche datée ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune