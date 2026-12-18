# Rapport — hints journal dans preflight

Étape : `review_journal_hints` (lignes périmées ou historiques)

Résumé : après rebuild, le preflight et le parcours surveillance exposent `stale_item_ids` et `historical_item_ids` pour éviter de journaliser des empreintes obsolètes. Les indicateurs 7.6 passent par un seul `preflight` (plus de double rebuild). Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/pilot_review_journal.py`, `src/asset_ia/product/pilot_preflight.py`, `src/asset_ia/ops/indicators.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_pilot_journal_hints.py`, `tests/e2e/test_parcours_m_hicp_preflight.py`, `docs/produit/corpus-manquant.md`.

Tests ajoutés : historical après rejeu ; stale empreinte. Suite entière : 879 passés, 1 ignoré. Validées : aucune.

Critères : hints cohérents orchestrateur / collect / CLI ; empreintes déposées inchangées.

Points restants : six décisions ; `expires_on`