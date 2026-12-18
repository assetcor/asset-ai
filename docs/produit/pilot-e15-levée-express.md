# E-15 — levée express (humain)

Prérequis : `dated_parametre_ipch.json` renseigné, `bash scripts/pilot_e15_post_dated_verify.sh` OK, journal **vide**.

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
```

## 1. Vérifier (sans écrire le journal)

```bash
bash scripts/pilot_e15_review_six.sh 2026121017
```

Attendu : `six dry-run OK`, pas de fichier `notes/pilot_review_journal.jsonl`.

## 2. Journaliser les six fiches

Décision par défaut : `rejeter` (fixture `tests/fixtures/pilot_checklist_rejeter.json`).

```bash
python3 scripts/pilot_e15_suggest_task_ids.py 2026121118 --count 6   # task_id attendus (optionnel)
export PILOT_E15_I_CONFIRM_JOURNAL_APPEND=1
bash scripts/pilot_e15_review_six.sh 2026121017
```

Variables optionnelles : `PILOT_E15_DECISION` (`rejeter` | `complements`), `PILOT_E15_CHECKLIST` (fichier JSON checklist S5.2).

Nouveau préfixe numérique à chaque nouvelle tentative. `bash scripts/pilot_e15_human_closure_check.sh` doit finir en **0**.

## 3. Contrôle

```bash
python3 scripts/pilot_e15_gate.py --require-human-clear   # code 0
python3 scripts/pilot_e15_progress.py                    # journal_line_count 6, human_blockers_remaining false
bash scripts/pilot_e15_human_closure_check.sh
```

## 4. Après gate 0 (relevé écart, pas automatique)

```bash
python3 scripts/pilot_e15_ecart_code_hint.py
```

Copier `suggested_code` dans `docs/specs/ecarts.json` (écart **E-15**) si tu clôtures le traitement outillage. `publishable` reste **false** ; aucune fiche `validated` par ce journal seul.

## Alternative — une fiche à la fois

```bash
bash scripts/pilot_e15_review_step.sh --task-id task-202612101701 --dry-run
bash scripts/pilot_e15_review_step.sh --task-id task-202612101701   # puis 702 … 706
```

Références : `pilot-e15-checklist-humain.md`, `pilot-e15-apres-saisie-datee.md`, `pilot-e15-cli-index.md`.