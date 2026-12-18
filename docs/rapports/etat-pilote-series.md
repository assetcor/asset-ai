# Rapport — séries restaurées à la reconstruction

Étape : reposer les instantanés déjà déposés, sans les réingérer

Résumé : les deux fichiers d'instantanés sont relus par empreinte. 14 + 5 séries sont restaurées. Les contributions, les indices I15 et les poids sont des preuves `calcul` de la méthode. Les taux annuels sont un `contexte` de la définition. Aucun nouveau millésime. Huit fiches restent candidates. La fiche datée reste bloquée. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_series_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_deposited_snapshots_are_restored_and_a_bad_file_hash_is_refused`, 1 passé. Série du fichier : 4 passés.

Critères d'acceptation :

- Dix-neuf séries liées : tenu
- Empreinte de fichier différente refusée : tenu
- Aucune validation : tenu

Pièges traités : réingérer un millésime ; lier une série inconnue

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
