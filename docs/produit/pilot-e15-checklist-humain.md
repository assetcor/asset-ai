# Checklist humaine — levée E-15

Cocher au fil de l’eau. Aucune étape par l’agent (voir `pilot-e15-livraison-agent.md`).

## Avant de commencer

Guide court : **`pilot-e15-levée-express.md`**

- [ ] `export PYTHONPATH=src` et `ASSET_IA_CORPUS_ROOT` pointent vers le corpus déposé
- [ ] `python3 scripts/pilot_e15_blocker_summary.py` — vue blocage (produit + corpus)
- [ ] `bash scripts/pilot_ipch_readonly_suite.sh` (quotidien E-15 + vague 1)
- [ ] `bash scripts/pilot_e15_verify_outillage.sh` → OK
- [ ] (optionnel) `bash scripts/pilot_pytest_full.sh` puis mettre à jour `ecarts.json` (E-15) + `bash scripts/pilot_ecarts_e15_check.sh`
- [ ] (optionnel) `bash scripts/pilot_pytest_quick.sh` (sans e2e six dry-run)
- [ ] `bash scripts/pilot_hicp_checks.sh` → six JSON, code 0

## Fiche datée (KC-06)

- [ ] `python3 scripts/pilot_hicp_reverify_deposited_sd.py` (code 0) — agent : OK déc. 2026
- [x] Écrire `dated_parametre_ipch.json` (2026-12-10 ; voir `dated_parametre_ipch.md`)
- [ ] Rebuild pilote ; écran déposé et `SCREEN_DIGESTS` à jour **si** empreintes changent (non requis tant que huit empreintes écran stables)
- [x] `bash scripts/pilot_e15_post_dated_verify.sh` → phase `review_decision` (vérifié agent)
- [x] `dated_fiche_parcours_ready` true (`pilot_e15_dated_parcours_guard.py`)

## Six revues (file `human_actions`)

Répéter tant que `next_action.kind == review_decision` (ou préparer d’un coup : `pilot_e15_prepare_review_bundle.py --out-dir …`, puis append fichier par fichier) :

- [ ] **Option pas à pas** : `bash scripts/pilot_e15_review_step.sh --task-id task-… --dry-run` puis sans `--dry-run` (×6)
- [ ] **Option manuelle** : `next_action` → `prepare_decision --verify-journal` → `journal_append` dry-run puis append
- [ ] **Option bundle** (journal vide) : `prepare_review_bundle.py --out-dir …` → `review_bundle_dry_run_append.sh` → append fichier par fichier
- [ ] **Option six** : `bash scripts/pilot_e15_review_six.sh <préfixe>` (dry-run bundle) puis `PILOT_E15_I_CONFIRM_JOURNAL_APPEND=1` et même commande
- [ ] `bash scripts/pilot_hicp_checks.sh` (sans `--pristine-deposited`)

## Clôture technique

- [ ] `python3 scripts/pilot_e15_gate.py --require-human-clear` → **code 0**
- [ ] `human_blockers_remaining` false dans `pilot_e15_operator_snapshot.py`
- [ ] `python3 scripts/pilot_e15_ecart_code_hint.py` → `gate_clear` true ; recopier `suggested_code` dans `docs/specs/ecarts.json` (E-15) si clôture documentée
- [ ] Poursuite vague 1 / KC-06 : `vague1-e15-files-paralleles.md`, dry-run `vague1-dry-run-scripts.md` ; SD : **ADR-0024** + `adr-0024-procedures.md`

## Références

- `pilot-e15-apres-saisie-datee.md`, `pilot-revue-workflow.md` (parcours **X**, **K**)
- Six fiches en revue sur dépôt vierge : constante `PILOT_DEPOSITED_IN_REVIEW_COUNT` (= 6)