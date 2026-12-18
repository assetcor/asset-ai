# ADR-0023 — Contrats JSON des sorties CLI pilote IPCH

## Statut
Décidé le 8 décembre 2026.

## Contexte
Les scripts de revue humaine impriment du JSON sur stdout. Sans schéma fixe, l’orchestrateur, les indicateurs 7.6 et les scripts pourraient diverger silencieusement.

## Décision
- Valider à l’émission les blocs publics (dont `pilot_hicp_checks_bundle` en sortie `--combined`) : `pilot_preflight_public`, `pilot_screen_verify`, `pilot_review_index`, `pilot_revue_shared`, `pilot_hicp_indicators` (branche `ok`), `pilot_review_journal_summary`, `pilot_e15_status`, `pilot_e15_human_actions`, `pilot_e15_progress`, `pilot_e15_next_action` (lecture seule E-15), `pilot_e15_prepared_decision` (préparation décision revue, sans append), `pilot_e15_gate_blocker`, `pilot_e15_operator_snapshot`, `pilot_e15_playbook_phase`, `pilot_e15_dated_parcours_guard`, `pilot_e15_blocker_summary`, `pilot_e15_ecart_code_hint` (suggestion texte écart E-15, lecture seule).
- La revue partagée est calculée une seule fois via `revue_shared_from_build` pour preflight et orchestrateur.
- `knowledge_metrics` reste hors JSON CLI public ; `accept()` sur les messages `knowledge.review.decision` en entrée des scripts append/décision.

## Conséquences
- Parcours e2e **H–X** et **Y** (invariants déposé) ancrent le comportement sur `ASSET_IA_CORPUS_ROOT`.
- `pilot_e15_gate.py` : code **4** avec `--require-human-clear` lorsque `human_blockers_remaining` est vrai (stderr `pilot_e15_gate_blocker` : progression + `next_action`).
- `orchestrator.task.create` (`pilot_task: hicp_surveillance`) expose `coverage.e15_status` même contrat que les CLI.
- `pilot_hicp_indicators` (branche `ok`) inclut `e15_status` et `human_actions` (contrats homonymes).
- `coverage.human_actions` sur `hicp_surveillance` aligné sur le 4ᵉ JSON de `pilot_hicp_checks_run.py` ; `coverage.next_action` sur le 6ᵉ (même dérivation que `pilot_e15_next_action.py`).
- Changer l’écran déposé ou le journal invalide les invariants documentés ; mise à jour humaine des empreintes et de `PILOT_DEPOSITED_IN_REVIEW_COUNT` si la file change.
- `pilot_e15_playbook_phase` expose `operator_hint` (texte fixe par phase) ; `pilot_e15_prepare_decision.py` le répète sur stderr en cas de précondition refusée.
- Après saisie `expires_on` : `pilot_e15_post_dated_verify.sh` et e2e `test_pilot_e15_post_dated_when_import_ready.py` partagent la garde `dated_fiche_parcours_ready()` (`pilot_e15_status`) ; CLI `pilot_e15_dated_parcours_guard.py` → `pilot_e15_dated_parcours_guard.v1.json`.
- `pilot_e15_gate.py --require-human-clear` : stderr `operator_hint` puis JSON `pilot_e15_gate_blocker`.