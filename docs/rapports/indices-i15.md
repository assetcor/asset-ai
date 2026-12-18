# Rapport — indices 2015=100, taux et poids

Étape : ingérer les indices déposés et relier les séries déjà restaurables

Résumé : le CSV I15, empreinte inchangée, entre pour la première fois comme cinq instantanés `prc_hicp_minr/M/I15`. Le millésime reste `2026-11-25T08:00:53Z`. La mention 2025=100 n'est pas appliquée. Ces indices et les cinq poids déjà déposés sont des preuves `calcul` de la méthode. Les cinq taux annuels sont un `contexte` de la définition. Les deux fiches restent candidates. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_sd.py`, `tests/test_hicp_sd_deposit.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `sd/ingest_i15_2026-11-25.json`, `notes/series_indices_taux_poids_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_deposited_indices_enter_as_i15`, 1 passé

Critères d'acceptation :

- Unité déposée I15 : tenu
- Cinq séries d'indices : tenu
- Fiches restées candidates : tenu

Pièges traités : réécrire la base en 2025=100 ; réingérer les taux et les poids

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
