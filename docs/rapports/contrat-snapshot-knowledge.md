# Rapport — contrat JSON du snapshot knowledge

Étape : valider les indicateurs Core Knowledge par un schéma dédié

Résumé : chaque appel à `snapshot` sur le dépôt knowledge renvoie un objet validé par `knowledge_snapshot.v1.json` : comptages par statut, arriéré de revue, file ouverte structurée, part contestée en chaînes décimales. Le rebuild pilote IPCH valide `knowledge_metrics` contre ce contrat. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `contracts/knowledge_snapshot.v1.json`, `src/asset_ia/akb/knowledge/metrics.py`, `tests/test_knowledge_metrics.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : les tests de snapshot et le test pilote principal valident le schéma. Suite entière : 838 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Schéma couvrant file et comptages : tenu
- Validation à l'émission du snapshot : tenu
- Pilote conforme au contrat : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : les indicateurs pilote pouvaient diverger silencieusement du format attendu par les agents

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune