# Rapport — citations JSON alignées sur la vue fiche

Étape : valider les citations Core Knowledge comme vues fiche avec alertes de revalidation

Résumé : chaque carte renvoyée par `render_citations` reprend le contenu validé de `get_item` (y compris `revalidation_alerts` lorsque la file est ouverte), plus l'indicateur `as_fact`. Avant retour, la vue fiche est validée par schéma et l'enveloppe `response_render_result` l'est aussi. Le HTML d'alerte de file reste inchangé. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/response/cite.py`, `contracts/response_render_result.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une citation avec alerte ouverte expose `revalidation_alerts` dans le JSON et `as_fact` à false ; les tests de restitution et un test pilote passent. Suite entière : 834 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Alertes structurées dans `citations[]` : tenu
- Validation schéma avant retour : tenu
- HTML de file inchangé : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : le moteur de réponse ne portait les alertes ouvertes qu'en HTML, pas dans le JSON consommé par les agents

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune