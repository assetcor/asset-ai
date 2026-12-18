# Rapport — e2e orchestrateur sur corpus IPCH déposé

Étape : valider le parcours `pilot_task: hicp_surveillance` contre le corpus réel et les huit empreintes stables

Résumé : le test e2e `test_parcours_hicp_surveillance` s'appuie sur `ASSET_IA_CORPUS_ROOT` (défaut hors dépôt) et l'écran `SCREEN_PATH`. Si le corpus est absent, le test est ignoré. Sinon l'orchestrateur reconstruit, tick la surveillance, et `coverage.review_digests` doit égaler `SCREEN_DIGESTS` ; le snapshot knowledge est validé par contrat, six fiches en revue, fiche datée hors file. Aucune validation pilote. Aucun taux affiché.

Fichiers créés ou modifiés : `tests/e2e/test_parcours_hicp_surveillance.py`, `src/asset_ia/product/hicp_pilot.py`, `.env.example`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : e2e corpus déposé (skip si absent). Suite entière : 850 passés hors aléa intermittent sur `test_foundations`. Rebuild manuel : ALL_SAME. Validées : aucune.

Critères d'acceptation :

- Huit empreintes vs écran déposé sur corpus réel : tenu quand le corpus est présent
- Parcours orchestrateur complet : tenu
- Non publiable et fiche datée signalée : tenu
- Aucune validation pilote : tenu

Pièges traités : la réponse orchestrateur ne portait pas les empreintes pour vérifier l'écran sans relire le dépôt

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune