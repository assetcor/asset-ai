# Workflow revue pilote IPCH (humain)

Périmètre : corpus déposé (`ASSET_IA_CORPUS_ROOT`), six fiches `under_review`, aucune `validated` via outillage actuel.

## Lecture seule (E-15 + vague 1)

Sans écrire le journal ni poser de décision :

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
export PYTHONPATH=src
bash scripts/pilot_operator_dashboard.sh                         # résumé stderr combiné
python3 scripts/pilot_operator_dashboard.py                      # dashboard_attention + review_queue_head
python3 scripts/pilot_vague1_operator_snapshot.py                # vague 1 seule
bash scripts/pilot_vague1_review_step.sh --task-id task-… --dry-run   # revue KC-06 (défaut dry-run)
bash scripts/pilot_vague1_rules_dry_run.sh --prefix 2026121514     # 4 règles
bash scripts/pilot_vague1_metier_dry_run.sh --prefix 2026121514  # définition + contribution
bash scripts/pilot_vague1_six_dry_run.sh --prefix 2026121514       # six fiches
```

Voir **`vague1-e15-files-paralleles.md`** (E-15 gate vs vague 1).

## Lecture seule du blocage E-15

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
PYTHONPATH=src python3 scripts/pilot_e15_operator_snapshot.py    # fiche datée produit + E-15 corpus
PYTHONPATH=src python3 scripts/pilot_dated_parametre_status.py   # fiche datée seule (dépôt produit)
PYTHONPATH=src python3 scripts/pilot_e15_status.py              # synthèse datée + revue corpus
PYTHONPATH=src python3 scripts/pilot_e15_gate.py --json       # strict ok → 0 ; --require-human-clear → 4 si E-15 ouvert
PYTHONPATH=src python3 scripts/pilot_e15_human_actions.py     # file de tâches humaines (sans décision auto)
PYTHONPATH=src python3 scripts/pilot_e15_next_action.py       # prochaine tâche suggérée
PYTHONPATH=src python3 scripts/pilot_e15_playbook_phase.py           # phase + operator_hint
PYTHONPATH=src python3 scripts/pilot_e15_prepare_decision.py --decision rejeter --task-id … --checklist tests/fixtures/pilot_checklist_rejeter.json --verify-journal
# (équivalent : journal_append --dry-run --message <fichier decision_message> ; stderr operator_hint si refus datée)
```

La sortie est validée par `contracts/pilot_e15_status.v1.json` (`import_ready`, `human_blockers_remaining`, `pristine_deposited`, compteurs revue).

## Clôture E-15 (six décisions, puis gate 0)

```bash
bash scripts/pilot_e15_review_six.sh <préfixe-numérique>          # dry-run
export PILOT_E15_I_CONFIRM_JOURNAL_APPEND=1
bash scripts/pilot_e15_review_six.sh <préfixe>                      # append ×6 + human_closure
# ou : bash scripts/pilot_e15_human_closure_check.sh après journal manuel
python3 scripts/pilot_e15_ecart_code_hint.py                        # suggested_code → docs/specs/ecarts.json
```

Guide court : `pilot-e15-levée-express.md`.

## Avant toute décision

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_hicp_checks.sh
```

Six blocs JSON sur stdout (verify, preflight public, E-15, human_actions, e15_progress, next_action) — un rebuild via `pilot_hicp_checks_run.py`.

Équivalent manuel : `verify_hicp_deposited_screen.py` puis `pilot_review_preflight.py --strict` (sans le troisième bloc E-15).

Avant la **première** décision journalisée sur un dépôt encore vierge :  
`verify_hicp_deposited_screen.py --pristine-deposited` (parcours **Z**). Après append, ne plus passer ce flag.

Vérifier : `screen_digests_aligned` vrai, `stale_item_ids` vide, `in_review` à jour.

Option orchestrateur : `orchestrator.task.create` avec `pilot_task: hicp_surveillance` et `corpus_root` — réutiliser `task_id`, `coverage.review_packets` / `review_journal`, et `coverage.e15_status` / `human_actions` / `e15_progress` / `next_action` (alignés sur le bundle checks).

## Par fiche `under_review`

1. Noter `packet_hash` dans `review_packets` pour la `canonical_key`.
2. Construire le message (sans l’envoyer au runtime seul) :

```bash
PYTHONPATH=src python3 scripts/pilot_review_decision.py \
  --item-id <canonical_key> \
  --decision rejeter \
  --task-id <task-...> \
  --checklist tests/fixtures/pilot_checklist_rejeter.json
```

Décisions CLI : `rejeter` ou `complements` uniquement (pas `valider`).

3. Relire le JSON, puis journaliser sur le **corpus** :

```bash
PYTHONPATH=src python3 scripts/pilot_review_journal_append.py \
  --dry-run --message /chemin/decision.json
PYTHONPATH=src python3 scripts/pilot_review_journal_append.py --message /chemin/decision.json
```

4. Re-preflight : `in_review` doit diminuer ; l’empreinte rejetée apparaît dans `historical_item_ids`.

## Fiche datée

Renseigner `docs/produit/dated_parametre_ipch.json` (jamais de date inventée), mettre à jour l’écran déposé et `SCREEN_DIGESTS`, puis rebuild.

## Parcours e2e (matrice 7.1)

Les ids `parcours-A` … `parcours-Z` (sans **G**) sont dans `contracts/test_matrix_7_1.v1.json`. **Suppléments E-15** (hors cette liste) :

| Fichier | Rôle |
|---|---|
| `tests/e2e/test_pilot_e15_post_dated_when_import_ready.py` | Après `expires_on` : snapshot, checks, prepare (garde = **K**) |
| `tests/test_scripts_pilot_e15_dated_guard_cli.py` | CLI `parcours_ready` produit |
| `tests/e2e/test_pilot_e15_post_dated_verify_deposited.py` | Script `post_dated_verify` (skip doux) |
| `tests/e2e/test_pilot_e15_verify_outillage_deposited.py` | Script `verify_outillage` + smoke |
| `tests/e2e/test_pilot_e15_blocker_summary_deposited.py` | CLI `blocker_summary` |
| `tests/e2e/test_pilot_e15_ecart_code_hint_deposited.py` | CLI `ecart_code_hint` (journal vide) |
| `tests/e2e/test_pilot_e15_human_closure_check_deposited.py` | `human_closure_check` gate 4 attendu |
| `tests/test_scripts_pilot_e15_ecart_code_hint_cli.py` | Garde `ASSET_IA_CORPUS_ROOT` |

| Id | Objet |
|---|---|
| H | Surveillance orchestrateur + empreintes déposées |
| I | CLI `pilot_review_index` |
| J | CLI `pilot_review_decision` |
| K | Import fiche datée si `expires_on` renseigné (skip si `dated_fiche_parcours_ready` false) |
| E-15-post-dated | Snapshot + checks + `prepare --verify-journal` après datée (même garde que K) |
| L | CLI `pilot_review_journal_status` |
| M | Alignement preflight / collect / orchestrateur |
| N | `verify_hicp_deposited_screen` |
| O | `pilot_hicp_checks.sh` (verify + preflight strict + E-15) |
| P | Coverage orchestrateur = champs revue de `preflight_public` |
| Q | Indicateurs 7.6 `pilot_hicp` = revue partagée preflight |
| R | `revue_shared_from_build` = `revue_shared_from_public` |
| S | `journal_append --dry-run` sur corpus déposé (sans écriture) |
| T | `pilot_hicp_checks.sh` → contrats verify + preflight + E-15 + human_actions |
| U | `pilot_review_preflight.py --strict` sur corpus propre |
| V | `journal_status` = journal preflight ; payload décision contractuel |
| W | Triangulation revue + E-15 : preflight snapshot, collect, orchestrateur, checks, CLI |
| X | Pipeline humain : checks → décision → dry-run append |
| Y | Invariants corpus déposé (`check_deposited_pilot_invariants`) |
| Z | CLI verify `--pristine-deposited` (dépôt vierge) |

## Références

- `docs/produit/pilot-ipch-operateur-e15.md` — parcours opérateur (checks, gate, file human_actions)
- `docs/produit/corpus-manquant.md` — dépôt SD, ADR-0022
- `docs/decisions/ADR-0022-journal-revue-pilote-ipch.md`
- `docs/rapports/pilote-ipch-bloc-outillage.md` — synthèse outillage
- `docs/rapports/pilot-hicp-checks-shell.md` — script verify + preflight
- `docs/rapports/contrat-preflight-public-pilote.md` — schémas JSON CLI
- `docs/rapports/contrat-index-revue-pilote.md` — index + revue partagée orchestrateur
- `docs/rapports/contrat-indicateurs-pilote-7-6.md` — indicateurs 7.6 + journal
- `docs/rapports/revue-partagee-build-preflight.md` — `revue_shared_from_build`
- `docs/rapports/parcours-s-dry-run-journal.md` — dry-run append sur corpus déposé
- `docs/rapports/parcours-t-checks-contrats.md` — contrats sur `pilot_hicp_checks.sh`
- `docs/rapports/parcours-u-preflight-strict.md` — preflight `--strict` CLI
- `docs/rapports/parcours-v-journal-payload.md` — journal + payload décision
- `docs/rapports/parcours-w-revue-triangulation.md` — triangulation revue
- `docs/rapports/parcours-x-pipeline-humain.md` — pipeline checks → dry-run
- `docs/rapports/parcours-y-invariants-depose.md` — invariants corpus déposé
- `docs/decisions/ADR-0023-contrats-json-cli-pilote-ipch.md`
- `docs/rapports/parcours-z-verify-pristine.md`
- `docs/rapports/pilote-ipch-cloture-outillage.md` — clôture outillage, actions E-15
- `docs/rapports/pilot-e15-status-cli.md` — statut lecture seule E-15
- `docs/rapports/pilot-e15-gate.md` — codes de sortie gate (1 / 4)
- `docs/rapports/orchestrateur-e15-status.md` — `coverage.e15_status`
- `docs/rapports/pilot-e15-operator-snapshot.md` — vue JSON opérateur produit + corpus
- `docs/rapports/pilot-operator-dashboard-dec2026.md` — dashboard E-15 + vague 1
- `docs/rapports/pilot-e15-human-actions.md` — file de tâches humaines