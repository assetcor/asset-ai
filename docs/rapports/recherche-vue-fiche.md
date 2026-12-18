# Rapport — résultats de recherche alignés sur la vue fiche

Étape : valider chaque résultat de recherche Core Knowledge comme une vue fiche complète

Résumé : la recherche FTS renvoie des cartes identiques à la lecture par clé. Avant retour, chaque résultat est validé par le schéma `knowledge_item_view` (y compris `revalidation_alerts` lorsqu'une file est ouverte) ; l'enveloppe `knowledge_search_result` l'est aussi. Le contrat de recherche documente cette règle. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `contracts/knowledge_search_result.v1.json`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le test T-KN-12 vérifie que chaque hit passe le schéma fiche ; les tests pilote IPCH et recherche existants passent. Suite entière : 834 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Validation schéma sur chaque résultat : tenu
- Message `knowledge.search` inchangé sur le fond : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : la recherche pouvait diverger silencieusement de la vue fiche validée par les agents

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune