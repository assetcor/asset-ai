# Index CLI — pilote IPCH / E-15

`ASSET_IA_CORPUS_ROOT` et `PYTHONPATH=src` requis sauf mention contraire.

**Chaîne typique** : `dated_parcours_guard` → `pilot_e15_smoke.sh` → `pilot_hicp_checks.sh` → (humain) `post_dated_verify` après `expires_on` → `prepare_decision` / append journal.

| Script | Corpus | Rôle |
|--------|--------|------|
| `pilot_e15_verify_outillage.sh` | non* | Guard + unitaires E-15 + matrice 7.1 ; smoke si corpus |
| `pilot_e15_smoke.sh` | oui | Entrée rapide : phase + gate (technique OK) |
| `pilot_e15_post_dated_verify.sh` | oui | Après `expires_on` : K + checks + phase (sinon message doux) |
| `pilot_e15_operator_snapshot.py` | oui | Produit + corpus + `gate_blocker` + `playbook_phase` |
| `pilot_operator_dashboard.py` | oui | E-15 + vague 1 + `dashboard_attention` (`pilot_operator_dashboard.v1.json`) |
| `pilot_operator_dashboard.sh` | oui | Résumé stderr du dashboard |
| `pilot_prochaines_actions.sh` | oui | Dashboard stderr + chemin `pilot-prochaines-actions-humaines.md` |
| `pilot_option_a_surveillance.sh` | oui | Option A : `--quick` / `--weekly` / `--full` ; `--install-cron` |
| `pilot_status_json.sh` | oui | Même JSON que `pilot_operator_dashboard.py` (stdout seul) |
| `pilot_ipch_readonly_suite.sh` | oui | E-15 smoke + `pilot_vague1_readonly_suite` |
| `pilot_vague1_sd_decision_worksheet_template.py` | oui | Modèle JSON décision ADR-0024 + état SD courant |
| `pilot_e15_playbook_phase.py` | oui | Phase + `playbook_doc` + `operator_hint` |
| `pilot_hicp_checks.sh` | oui | Six JSON : verify → … → `next_action` |
| `pilot_rebuild_deposited_screen.py` | oui | Regénère écran stable + JSON `pre_replay_digests` (maj manuelle `SCREEN_DIGESTS` / journal) |
| `pilot_hicp_reverify_deposited_sd.py` | oui | Relecture SD + Ribe vs contrôle épinglé |
| `pilot_hicp_checks_bundle.py` | oui | Idem ; `--combined` = un objet |
| `pilot_dated_parametre_status.py` | non | Fiche datée (`docs/produit/`) |
| `pilot_dated_parametre_pending.py` | non | Aperçu / `--write` valeurs convenues |
| `pilot_dated_vintage_compare.py` | oui | Ancien/nouveau millésime CSV (fiche datée janv.–sept.) ; `--new-rates` / `--new-contributions` |
| `pilot_e15_dated_parcours_guard.py` | non | `parcours_ready` (parcours K / post-datée) |
| `pilot_e15_blocker_summary.py` | opt. | Fiche datée + guard ; phase/hint/`next_action` si corpus |
| `pilot_e15_status.py` | oui | `e15_status` |
| `pilot_e15_human_actions.py` | oui | File de tâches |
| `pilot_e15_progress.py` | oui | Compteurs |
| `pilot_e15_ecart_code_hint.py` | oui | Texte suggéré pour `ecarts.json` E-15 ; option `PILOT_ECART_SUITE_NOTE` |
| `pilot_ecarts_e15_check.sh` | opt. | `test_ecarts_e15_code_snapshot` + alignment hint si corpus |
| `pilot_e15_next_action.py` | oui | Prochaine tâche |
| `pilot_e15_gate.py` | oui | Codes 0 / 1 / 2 / 4 ; stderr `operator_hint` + `gate_blocker` si `--require-human-clear` |
| `pilot_e15_prepare_decision.py` | oui | Message revue (`review_decision` seulement) ; `--verify-journal` |
| `pilot_e15_prepare_review_bundle.py` | oui | Six messages en une passe (sans append) ; `--out-dir` |
| `pilot_e15_review_bundle_dry_run_append.sh` | oui | Dry-run append pour chaque fichier du bundle |
| `pilot_e15_review_step.sh` | oui | Une fiche : prepare + append (`--dry-run` d’abord) |
| `pilot_e15_suggest_task_ids.py` | non | Six `task_id` pour `review_step` |
| `pilot_e15_human_closure_check.sh` | oui | Checks + progress + gate ; si code 0, affiche `ecart_code_hint` |
| `pilot_pytest_full.sh` | oui | Suite complète (~1041/16) ; `.pytest-full-last.log` + `EXIT:…` ; `--no-log` |
| `pilot_pytest_quick.sh` | oui | Sans e2e six dry-run (~1051/18, 24/12) ; `.pytest-quick-last.log` |
| `pilot_post_e15_e2e_key.sh` | oui | Sous-ensemble e2e post-E-15 (~8 tests) |
| `pilot_vague1_publication_preflight.py` | oui | JSON gates KC ; code 1 si blockers |
| `pilot_vague1_publication_preflight.sh` | oui | Option `--with-readonly` |
| `pilot_vague1_publication_packet_index.py` | oui | Empreintes journal E-15 ×6 (relecteur KC) |
| `pilot_vague1_publication_relector_brief.py` | oui | Brief Markdown (~1 min rebuild) : statuts, checklist corpus, empreintes |
| `pilot_kc_validation_decision.py` | oui | Message `valider` KC (journal séparé, ADR-0025) ; checklist 7/7 |
| `pilot_kc_validation_journal_append.py` | oui | Append `notes/pilot_kc_validation_journal.jsonl` ; `--dry-run` d’abord |
| `pilot_kc_validation_step.sh` | oui | Une fiche : decision `valider` + append KC (`--write` pour corpus) |
| `pilot_vague1_corpus_checklists_status.py` | oui | Worksheets S5.2 ×6 sans rebuild (`pilot_vague1_corpus_checklists_status.v1.json`) |
| `pilot_vague1_corpus_checklists_status.sh` | oui | Wrapper du script ci-dessus ; `--markdown` |
| `pilot_release_check.sh` | oui | Readonly + ecarts + preflight ; `--with-e2e-key` optionnel |
| `pilot_kc06_coverage.py` | oui | Vague 1 : `kc06_ready` par fiche (`pilot_kc06_coverage.v1.json`) |
| `pilot_vague1_priorities.py` | oui | File revue vague 1 + contexte E-15/SD (`pilot_vague1_priorities.v1.json`) |
| `pilot_vague1_next_action.py` | oui | Prochaine fiche KC-06 + guides (`pilot_vague1_next_action.v1.json`) |
| `pilot_vague1_review_step.sh` | oui | Prochaine fiche : decision + append (`--dry-run` défaut ; `--write` journal) |
| `pilot_vague1_rules_dry_run.sh` | oui | Dry-run des 4 règles `#1,#2,#4,#6` (`--prefix` → task-ids) |
| `pilot_vague1_metier_dry_run.sh` | oui | Dry-run définition + contribution (`…13`, `…15`) |
| `pilot_vague1_six_dry_run.sh` | oui | Dry-run des six `under_review` (`…11`–`…16`) |
| `pilot_vague1_dated_expiry_hint.py` | oui | Surveillance `expires_on` datée : `severity` + checklist (`pilot_vague1_dated_expiry_hint.v1.json`) |
| `pilot_vague1_sd_decision_hint.py` | oui | ADR-0024 : gaps SD + `decision_pending` (`pilot_vague1_sd_decision_hint.v1.json`) |
| `pilot_vague1_operator_snapshot.py` | oui | Priorités + hints datée/SD + `human_attention` (`pilot_vague1_operator_snapshot.v1.json`) |
| `pilot_vague1_smoke.sh` | oui | Priorities + KC-06 + SD reverify + statut datée + snapshot stderr |
| `pilot_vague1_readonly_suite.sh` | oui | Smoke + dashboard ; `--with-six-dry-run` optionnel |
| `pilot_e15_review_six.sh` | oui | Six× `review_step` ; append si `PILOT_E15_I_CONFIRM_JOURNAL_APPEND=1` |
| `pilot_review_*` | oui | Index, preflight, décision, journal (voir `pilot-revue-workflow.md`) |
| `verify_hicp_deposited_screen.py` | oui | Empreintes ; `--pristine-deposited` une fois |

\* `verify_outillage` : optionnel `ASSET_IA_CORPUS_ROOT` pour inclure le smoke.

Playbooks : `pilot-ipch-operateur-e15.md`, `pilot-operateur-quotidien.md`, `pilot-handoff-publication-kc.md`, `vague1-publication-operateur.md`, `pilot-e15-levée-express.md`, `pilot-e15-apres-saisie-datee.md`, `pilot-e15-livraison-agent.md`, `pilot-e15-checklist-humain.md`, `pilot-revue-workflow.md`. Rapports : `pilot-e15-rapports-index.md`.