# Rapport — vérification avant journal et rejeu rebuild

Étape : contrôle d'index avant append, rejeu au second rebuild, indicateurs 7.6

Résumé : `verify_message_against_pilot_index` rebuild le pilote et refuse un message dont l'empreinte ne correspond pas à `review_packets`. `append_journal_entry` l'appelle par défaut. Un test prouve le rejeu au second rebuild avec empreintes stables. `collect(..., pilot_corpus_root=…)` expose `review_journal` ; `pilot_review_journal_status.py` imprime le même résumé. Aucune écriture sur le corpus déposé dans les tests.

Fichiers créés ou modifiés : `src/asset_ia/product/pilot_review_journal.py`, `src/asset_ia/ops/indicators.py`, `scripts/pilot_review_journal_status.py`, `tests/test_pilot_review_journal.py`, `tests/test_p76_indicators.py`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : rejeu second rebuild ; refus append hors index ; verify ; indicateurs journal vide. Rejeu après `rerun_while_in_review` et empreintes finales. Suite entière : 870 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Append refusé si empreinte ≠ index : tenu
- Rejeu intégré au rebuild (fixture) : tenu
- Indicateurs journal sans inventer : tenu
- Empreintes déposées inchangées : tenu

Pièges traités : ligne journal avec empreinte obsolète

Écarts avec la spécification : aucun

Points à vérifier restants : journaliser les six décisions ; `expires_on`

Questions : aucune

Décisions à documenter (ADR) : aucune (ADR-0022 déjà)