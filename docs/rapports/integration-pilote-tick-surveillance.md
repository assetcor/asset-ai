# Rapport — intégration pilote IPCH et tick surveillance

Étape : enchaîner le rebuild pilote et le message `knowledge.surveillance.tick` sans déplacer les empreintes déposées

Résumé : `run_pilot_surveillance_tick` vérifie les huit empreintes contre `SCREEN_DIGESTS`, envoie `knowledge.surveillance.tick` (orchestrateur ou surveillance), refuse une expiration enfilée et aligne les empreintes de file ouverte sur l'écran. La réponse message doit coïncider avec le snapshot relu sur le dépôt. Les garde-fous sont factorisés avec `run_pilot_surveillance`. La fiche datée sans `expires_on` reste hors scan. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : rebuild fixture puis tick orchestrateur conserve les empreintes et journalise le snapshot. Suite entière : 847 passés hors aléa intermittent sur `test_foundations`. Le corpus réel reste ALL_SAME sur rebuild. Validées : aucune.

Critères d'acceptation :

- Tick pilote via message typé : tenu
- Huit empreintes stables : tenu
- Pas d'expiration sur état pilote : tenu
- Aucune validation pilote : tenu

Pièges traités : le message tick existait mais n'était pas relié au parcours pilote ni aux mêmes garde-fous que `run_pilot_surveillance`

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune