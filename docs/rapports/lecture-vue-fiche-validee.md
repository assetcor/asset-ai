# Rapport — lecture par clé validée comme vue fiche

Étape : valider chaque lecture `get_item` contre le schéma de vue fiche avant retour

Résumé : la récupération par clé canonique construit la carte puis la valide avec `knowledge_item_view` (alertes de revalidation, contrôles, digest, etc.) avant tout retour, y compris via `knowledge.get`. La recherche appliquait déjà cette règle ; lecture et recherche sont alignées. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le test message `knowledge.get` valide explicitement le payload ; la suite entière confirme l'absence de régression. Suite entière : 834 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Validation schéma sur `get_item` : tenu
- Parité avec la recherche : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : une divergence silencieuse entre lecture directe et résultats de recherche était encore possible

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune