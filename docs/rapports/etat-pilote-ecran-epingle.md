# Rapport — écran stable épinglé

Étape : refuser une reconstruction dont les empreintes ne sont plus celles de l'écran déposé

Résumé : l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` est relu quand les dépôts du corpus sont actifs. Les huit empreintes reconstruites sont les mêmes. Une empreinte différente est refusée. L'écran ne contient pas de case cochée. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_ecran_epingle_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_a_changed_screen_digest_is_refused`, 1 passé. Série du fichier : 10 passés. Reconstruction du corpus : empreintes identiques.

Critères d'acceptation :

- Corpus conforme à l'écran déposé : tenu
- Empreinte changée refusée : tenu
- Aucune validation : tenu

Pièges traités : changer le paquet sans changer l'écran que le relecteur a sous les yeux

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte de l'écran stable

Questions : aucune

Décisions à documenter (ADR) : aucune
