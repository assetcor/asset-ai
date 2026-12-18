# Rapport — bundle prepare revue (six messages)

Étape : outillage E-15 — `pilot_e15_prepare_review_bundle.py`

Résumé : CLI et API `prepare_review_bundle` génèrent les six `decision_message` vérifiés contre l’index courant, **sans** écrire `pilot_review_journal.jsonl`. Un seul rebuild pilote par bundle. Script `pilot_e15_review_bundle_dry_run_append.sh` valide les six dry-run sur corpus déposé (OK déc. 2026, `/tmp/pilot-revue-messages`).

Fichiers : `src/asset_ia/product/pilot_e15_prepare_decision.py`, `scripts/pilot_e15_prepare_review_bundle.py`, `contracts/pilot_e15_review_bundle.v1.json`, tests `test_pilot_e15_prepare_decision.py`, doc CLI / playbook.

Tests : `test_prepare_review_bundle_for_pending_reviews` ; suite globale inchangée en attente de re-run complet.

Critères : schéma bundle ; `journal_dry_run_ok` par item ; append reste humain.

Questions : aucune.