# Rapport — index de revue dans le rebuild pilote

Étape : exposer `review_packets` (empreintes et alignement écran) dans le statut rebuild et l'orchestrateur

Résumé : `build_pilot_candidates` renvoie `review_packets` via `pilot_review_index`. La tâche `pilot_task: hicp_surveillance` les reprend dans `coverage.review_packets` avec le snapshot. Le parcours e2e vérifie huit entrées de file alignées sur l'écran déposé (six en revue active). Aucune décision n'est envoyée. Les huit empreintes stables restent. Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `tests/test_orchestrator.py`, `tests/e2e/test_parcours_hicp_surveillance.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : rebuild et e2e portent l'index ; orchestrateur fixture inclut la clé. Suite entière : 858 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Index dans le rebuild : tenu
- Index dans coverage orchestrateur : tenu
- Six fiches alignées sur corpus réel : tenu
- Aucune validation pilote : tenu

Pièges traités : l'index n'était accessible qu'en appelant une fonction séparée après rebuild

Écarts avec la spécification : aucun

Points à vérifier restants : décisions humaines sur les six fiches avec empreinte citée ; `expires_on` si besoin

Questions : aucune

Décisions à documenter (ADR) : aucune