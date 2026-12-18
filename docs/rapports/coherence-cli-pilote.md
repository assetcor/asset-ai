# Rapport — cohérence CLI pilote (valider, preflight, index)

Étape : refus `valider` en amont ; index via preflight unique dans `asset_ia`

Résumé : `pilot_review_decision_from_corpus` et la CLI n'acceptent plus `valider` (aligné sur le journal). La logique `preflight` vit dans `asset_ia.product.pilot_preflight` ; `pilot_review_index.py` et `pilot_review_preflight.py` la partagent. Les parcours I et M restent valides. Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/pilot_preflight.py`, `src/asset_ia/product/hicp_pilot.py`, `src/asset_ia/product/pilot_review_journal.py`, `scripts/pilot_review_index.py`, `scripts/pilot_review_preflight.py`, `scripts/pilot_review_decision.py`, `tests/test_pilot_review_journal.py`, `tests/test_scripts_pilot_preflight.py`, `docs/decisions/ADR-0022-journal-revue-pilote-ipch.md`, `docs/produit/corpus-manquant.md`.

Tests ajoutés : refus `valider` dans from_corpus. Suite entière : 877 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Pas de chemin script/journal pour valider : tenu
- Un seul rebuild pour index et preflight : tenu
- Empreintes déposées : inchangées

Écarts : aucun

Points restants : six décisions humaines ; `expires_on`

ADR : mention CLI dans ADR-0022