# Rapport — empreintes affichées

Étape : montrer sur l'écran l'empreinte que la décision doit citer

Résumé : chaque fiche affiche l'empreinte de son paquet. Cette empreinte est celle que `decide_matching_packet` exige. Huit empreintes sont visibles. Les cases restent décochées. Aucune décision n'est prise. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_2026-11-25.html`, `notes/revue_file_empreintes_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : l'empreinte calculée est dans l'écran. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 15 passés.

Critères d'acceptation :

- Empreinte visible et identique au paquet : tenu
- 56 cases décochées : tenu
- Aucune validation : tenu

Pièges traités : demander une empreinte que l'écran ne montre pas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
