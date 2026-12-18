# E-15 — après saisie humaine de la fiche datée

**Prérequis** : `docs/produit/dated_parametre_ipch.json` renseigné avec source, `recorded_at` et **`expires_on` lu sur la source primaire** (jamais inventé par l’agent).

Vérifier la phase avant chaque session :

```bash
export PYTHONPATH=src
python3 scripts/pilot_e15_dated_parcours_guard.py   # parcours_ready doit être true
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_e15_playbook_phase.py   # phase + operator_hint
```

## 1. Rebuild et écran

1. Rebuild pilote sur `ASSET_IA_CORPUS_ROOT` (pins déposés inchangés sauf décision produit).
2. Mettre à jour l’écran de revue déposé et `SCREEN_DIGESTS` dans le code si les empreintes changent.
3. Vérifier :

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
export PYTHONPATH=src
bash scripts/pilot_e15_post_dated_verify.sh   # K + checks + phase
# ou manuellement :
pytest tests/e2e/test_parcours_k_hicp_dated_import.py tests/e2e/test_pilot_e15_post_dated_when_import_ready.py -q
```

`dated_fiche_product.import_ready` doit être **true** ; `next_action` peut passer à `review_decision` pour la première fiche.

## 2. Revues journal (six fiches)

**Recommandé** — six dry-run puis append (garde-fou env) :

```bash
bash scripts/pilot_e15_review_six.sh 2026121019          # dry-run : bundle + 6 verify (journal intact)
export PILOT_E15_I_CONFIRM_JOURNAL_APPEND=1
bash scripts/pilot_e15_review_six.sh 2026121019          # append une fiche par tour + gate
```

Ou une fiche à la fois :

```bash
python3 scripts/pilot_e15_suggest_task_ids.py 2026121017
bash scripts/pilot_e15_review_step.sh --task-id task-202612101701 --dry-run
bash scripts/pilot_e15_review_step.sh --task-id task-202612101701
# répéter avec les cinq autres task_id
```

**Option** — préparer les six messages d’un coup (dry-run journal, **sans** append) :

```bash
python3 scripts/pilot_e15_prepare_review_bundle.py \
  --decision rejeter \
  --task-id-prefix 2026121016 \
  --checklist tests/fixtures/pilot_checklist_rejeter.json \
  --out-dir /tmp/pilot-revue-messages
```

Vérifier tous les dry-run d’un coup :

```bash
bash scripts/pilot_e15_review_bundle_dry_run_append.sh /tmp/pilot-revue-messages
```

Puis append fiche par fiche avec les JSON du répertoire (ordre `bundle.json`), ou procéder en boucle manuelle ci-dessous.

Pour chaque entrée `review_decision` (ou tant que `next_action.kind == review_decision`) :

```bash
python3 scripts/pilot_e15_prepare_decision.py \
  --decision rejeter \
  --task-id <task-...> \
  --checklist tests/fixtures/pilot_checklist_rejeter.json \
  --verify-journal
```

Extraire `decision_message` → fichier JSON, puis :

```bash
python3 scripts/pilot_review_journal_append.py --dry-run --message <fichier>
python3 scripts/pilot_review_journal_append.py --message <fichier>
bash scripts/pilot_hicp_checks.sh   # sans --pristine-deposited
```

`human_blockers_remaining` doit finir à **false** quand datée + revues + journal cohérent.

## 3. Gate publication technique

```bash
bash scripts/pilot_e15_human_closure_check.sh   # checks + progress + gate (exit 0 attendu)
# ou :
python3 scripts/pilot_e15_gate.py --require-human-clear
```

Puis parcours métier vague 1 / KC-06 selon specs (hors périmètre de ce guide).

## Références

- `docs/produit/pilot-ipch-operateur-e15.md`
- `docs/produit/pilot-revue-workflow.md` (parcours **K**, **X**)
- `docs/rapports/pilote-ipch-cloture-outillage.md`
- Écart **E-15** : `docs/specs/ecarts.json` (`treatment: code_aligne` après levée outillage)