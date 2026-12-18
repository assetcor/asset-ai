# Rapport — séries de contributions comme preuves

Étape : résoudre un jeu de données déposé

Résumé : un lien `jeu_de_donnees` se résout vers l'empreinte d'un instantané Source Data. Une empreinte différente est refusée. Les quatre séries `prc_hicp_ctr` du dépôt du 2026-11-25 sont restaurées sans nouveau millésime et liées à `ck.inflation.contribution_to_hicp`, qui reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/source_data/store.py`, `tests/test_dataset_evidence.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/series_contributions_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `tests/test_dataset_evidence.py`, 3 passés, avec `tests/test_kc06.py`

Critères d'acceptation :

- Instantané connu résolu par son empreinte : tenu
- Empreinte modifiée refusée : tenu
- Fiche restée candidate : tenu

Pièges traités : réingérer les séries, ce qui aurait créé un autre millésime

Écarts avec la spécification : `rapport_asset_play` reste non résolu

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
