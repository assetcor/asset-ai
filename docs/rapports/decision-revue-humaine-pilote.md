# Rapport — décision de revue humaine pilote IPCH

Étape : aider le relecteur à construire `knowledge.review.decision` avec l'empreinte affichée

Résumé : `pilot_review_index` liste les fiches en file avec `packet_hash`, empreinte écran et alignement. `pilot_review_decision_payload` calcule l'empreinte du paquet de revue, la compare à `SCREEN_DIGESTS` par défaut, et valide le payload `knowledge_review_decision.v1.json` sans envoyer de décision (l'humain envoie le message). Un parcours e2e importe la fiche datée sur corpus déposé seulement si `dated_parametre_ipch.json` porte une date. Les huit empreintes restent tant que `expires_on` est null. Aucune validation automatique.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `tests/e2e/test_parcours_hicp_dated_import.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : payload de décision aligné sur l'écran ; e2e daté conditionnel (skip si date absente). Suite entière : 858 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Empreinte du paquet dans le payload : tenu
- Refus si écart à l'écran déposé : tenu
- E2e daté opt-in humain : tenu
- Aucune validation pilote automatique : tenu

Pièges traités : le relecteur devait recopier l'empreinte à la main sans garde-fou

Écarts avec la spécification : aucun

Points à vérifier restants : décider sur les six fiches en revue ; remplir `expires_on` si la fiche datée doit entrer

Questions : aucune

Décisions à documenter (ADR) : aucune