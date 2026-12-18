# Rapport — preflight --strict et conftest empreintes

Étape : garde CI/humain ; restauration `SCREEN_DIGESTS` entre tests

Résumé : `strict_preflight_issues` fait échouer `pilot_review_preflight.py --strict` si `stale_item_ids` non vide ou empreintes hors écran. Fixture autouse `tests/conftest.py` restaure `SCREEN_DIGESTS` après chaque test. Guide `docs/produit/pilot-revue-workflow.md` pour les six décisions. Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/pilot_preflight.py`, `scripts/pilot_review_preflight.py`, `tests/conftest.py`, `tests/test_pilot_preflight_strict.py`, `docs/produit/pilot-revue-workflow.md`, `docs/produit/corpus-manquant.md`.

Tests ajoutés : strict_preflight_issues. Suite entière : 880 passés, 1 ignoré. Validées : aucune.

Points restants : six décisions sur corpus ; `expires_on`