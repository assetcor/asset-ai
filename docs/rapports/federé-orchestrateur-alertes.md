# Rapport — alertes dans la recherche fédérée et l'orchestrateur

Étape : porter les alertes ouvertes de revalidation dans la recherche fédérée et le journal du parcours concept

Résumé : un hit knowledge de la recherche fédérée inclut `revalidation_alerts` lorsque la fiche est concernée, en plus des avertissements texte. Lors d'un parcours concept réussi, le journal `knowledge.get` de l'orchestrateur reprend les mêmes alertes dans `details`, et la restitution citation les expose déjà en JSON. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/governance/federated.py`, `src/asset_ia/orchestrator.py`, `tests/test_federated_search.py`, `tests/test_orchestrator.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une fiche validée expirée en file transmet les alertes dans la recherche fédérée ; le parcours concept consigne les alertes au journal et dans la citation. Suite entière : 836 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Alertes structurées dans les hits fédérés knowledge : tenu
- Journal orchestrateur avec alertes : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : l'investigation via recherche fédérée ou le parcours A ne voyait l'alerte ouverte qu'en texte libre dans warnings

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune