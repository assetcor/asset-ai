# Index — docs produit pilote IPCH (déc. 2026)

Lecture opérateur : `scripts/README.md`, index CLI `pilot-e15-cli-index.md`.

## Quotidien

| Doc / script | Rôle |
|--------------|------|
| `pilot-operateur-quotidien.md` | Routine jour / semaine / release |
| `pilot-prochaines-actions-humaines.md` | Priorités SD / datée / revue / E-15 |
| `pilot-fin-session-agent.md` | Fin session outillage ; quoi dire à l’agent |
| `pilot_ipch_readonly_suite.sh` | E-15 smoke + vague 1 dashboard |
| `pilot_operator_dashboard.py` | JSON `dashboard_attention`, `review_queue_head` |
| `pilot_prochaines_actions.sh` | Dashboard + lien doc priorités |
| `pilot_option_a_surveillance.sh` | Option A : surveillance `--quick` / `--weekly` / `--full` |

## Vague 1 / KC-06

| Doc | Rôle |
|-----|------|
| `vague1-kc06-operateur.md` | Hub |
| `vague1-revue-index.md` | Six fiches + CLI |
| `vague1-dry-run-scripts.md` | Batch dry-run + `task-id` |
| `vague1-e15-files-paralleles.md` | Gate E-15 vs revue métier |
| `vague1-human-attention.md` | Tags dashboard |
| `vague1-publication-operateur.md` | Après E-15 : ordre et contrôles avant `validated` KC |
| `pilot-premier-commit-git.md` | Premier commit du dépôt (hors corpus) sur ordre humain |
| `scripts/pilot_vague1_publication_preflight.sh` | Gates avant campagne `validated` KC (JSON + exit code) |
| `scripts/pilot_kc_validation_decision.py` | Message `valider` → journal `pilot_kc_validation_journal.jsonl` (ADR-0025) |
| `scripts/pilot_kc_validation_journal_append.py` | Append validation KC sur corpus (`--dry-run` d’abord) |
| `scripts/pilot_kc_validation_step.sh` | Une fiche : `valider` + append KC (worksheet corpus auto ; `--write`) |
| `scripts/pilot_vague1_publication_packet_index.py` | Empreintes journal E-15 ×6 vs écran déposé |
| `scripts/pilot_vague1_publication_relector_brief.py` | Brief Markdown campagne relecteur KC |
| `vague1-publication-relector-parcours.md` | Parcours 1→6 + datée (empreintes écran 17/12) |
| `pilot-handoff-publication-kc.md` | Synthèse handoff relecteur après outillage vert |
| `scripts/pilot_post_e15_e2e_key.sh` | Sous-ensemble e2e post-E-15 (~5 min) |
| `scripts/pilot_release_check.sh` | Readonly + ecarts + preflight (avant KC / tag) |
| `vague1-revue-index.md` + guides `vague1-revue-*.md` | Six fiches et hors file |
| `vague1-revue-checklists-corpus-etat.md` | Six worksheets S5.2 (`pilot_vague1_corpus_checklists_status.sh`, contrat `pilot_vague1_corpus_checklists_status.v1.json`) |
| `vague1-revue-fiche1-checklist-corpus.md` / `vague1-revue-fiche6-checklist-corpus.md` | Détail append #1 / #6 |

## E-15 outillage

| Doc | Rôle |
|-----|------|
| `pilot-e15-levée-express.md` | Six append journal |
| `pilot-e15-checklist-humain.md` | Cocher levée |
| `pilot-revue-workflow.md` | Parcours humain |
| `pilot-ipch-operateur-e15.md` | Hub E-15 |

## SD / datée

| Doc | Rôle |
|-----|------|
| `ADR-0024` + `adr-0024-procedures.md` | Transcription SD sept. 2026 |
| `vague1-dated-expiry-operateur.md` | `expires_on` |
| `dated_parametre_ipch.md` | Fiche datée produit |

## Qualité / écarts

| Doc / script | Rôle |
|--------------|------|
| `docs/specs/ecarts.json` | E-15 et autres écarts |
| `pilot_ecarts_e15_check.sh` | Garde champ `code` E-15 |
| `pilot-pytest-e2e-lents.md` | e2e longs |
| `docs/rapports/pilot-pytest-compteurs-dec2026.md` | **1041/16** full (18/12) |
| `docs/rapports/pilot-pytest-quick-2026-12-18.md` | Rapport mesure quick + correctifs e2e |

Rapports agent : `pilot-e15-rapports-index.md`, `docs/rapports/pilot-revue-index-operateur-dec2026.md` (hub relecture), `docs/rapports/pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md`, `docs/rapports/pilot-revue-prochaines-etapes-dec2026.md`, `docs/rapports/vague1-outillage-revue-dec2026.md`, `docs/rapports/pilote-outillage-bilan-dec2026.md`.