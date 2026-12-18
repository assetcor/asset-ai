# Rapport — `pilot_e15_prepare_decision`

Étape : enchaîner `next_action` et `pilot_review_decision` sans append automatique.

Résumé : si la prochaine action est `review_decision`, calcule `decision_message` (`knowledge.review.decision` validé par `accept`) et renvoie `next_action` + message sous `pilot_e15_prepared_decision.v1.json`. Option CLI `--verify-journal` : même contrôle que `journal_append --dry-run` et champ `journal_dry_run_ok`. Refuse (`PRECONDITION_FAILED`, code CLI **1**) pour `dated_fiche`, `journal_stale` ou absence d’action. Pas de `valider` ; append humain ensuite (parcours **X**).

Fichiers : `src/asset_ia/product/pilot_e15_prepare_decision.py`, `scripts/pilot_e15_prepare_decision.py`, `contracts/pilot_e15_prepared_decision.v1.json`, `docs/produit/pilot-ipch-operateur-e15.md`, `docs/produit/pilot-revue-workflow.md`.

Tests : `tests/test_pilot_e15_prepare_decision.py` (corpus minimal, `verify_message_against_pilot_index` comme `journal_append --dry-run`, refus datée) ; `tests/e2e/test_pilot_e15_prepare_decision_deposited.py` (refus tant que fiche datée bloque). Validées : aucune.