# Rapport — parcours I index revue CLI

Étape : e2e script `pilot_review_index` + contrat checklist + dispatch rejeter documenté en test

Résumé : le parcours I compare la sortie CLI au rebuild sur corpus déposé (six fiches `under_review`, huit paquets alignés sur `SCREEN_DIGESTS`). Le contrat `pilot_review_checklist.v1.json` valide les fichiers passés à `pilot_review_decision.py`. Un test unitaire prouve qu'un `knowledge.review.decision` pilote **rejeter** dispatché change bien le statut — hors corpus déposé, sans valider de fiche. Aucune décision automatique sur le pilote réel.

Fichiers créés ou modifiés : `contracts/pilot_review_checklist.v1.json`, `contracts/test_matrix_7_1.v1.json`, `tests/e2e/test_parcours_hicp_review_index.py`, `tests/test_hicp_pilot.py`, `tests/test_scripts_pilot_review.py`, `src/asset_ia/product/hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : parcours I ; contrat checklist ; dispatch rejeter fixture. Suite entière : 863 passés, 1 ignoré (matrice 7.1 inclut parcours-I). Validées : aucune sur corpus déposé.

Critères d'acceptation :

- CLI index = rebuild : tenu (parcours I)
- Empreintes déposées inchangées dans l'étape : tenu
- Chemin humain handle documenté par test dispatch : tenu
- Pas de validation pilote auto : tenu

Pièges traités : confusion entre message construit et message envoyé

Écarts avec la spécification : aucun

Points à vérifier restants : six décisions sur corpus réel ; `expires_on` si besoin

Questions : aucune

Décisions à documenter (ADR) : aucune