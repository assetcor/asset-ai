# Vague 1 — scripts dry-run (six fiches)

Lecture seule sur le corpus : **`pilot_review_decision`** puis **`pilot_review_journal_append --dry-run`**. Aucun append réel.

Après journal E-15 rejoué (`review_queue_remaining: 0`), `pilot_vague1_six_dry_run.sh`, `pilot_vague1_rules_dry_run.sh` et `pilot_vague1_metier_dry_run.sh` sortent en **OK** sans exécuter les dry-run (`complements` ≠ `validated`). Utiliser `pilot_governance()` / horloge datée pour les rebuilds. Suite : **`vague1-publication-operateur.md`**.

## Convention `task-id`

- Format : `task-[0-9]{4,12}` (`src/asset_ia/ids.py`).
- Avec **`--prefix P`** (10–12 chiffres), les scripts posent :

| Suffixe | # file | Clé |
|---------|--------|-----|
| `P`+`11` | 1 | `ck.inflation.biens_hors_energie_label` |
| `P`+`12` | 2 | `ck.inflation.classification_break` |
| `P`+`13` | 3 | `ck.inflation.contribution_to_hicp` |
| `P`+`14` | 4 | `ck.inflation.cutoff_september_2026` |
| `P`+`15` | 5 | `ck.inflation.hicp_euro_area` |
| `P`+`16` | 6 | `ck.inflation.non_energy_components_label` |

Exemple : `--prefix 2026121514` → `task-202612151411` … `task-202612151416`.

## Scripts

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_vague1_review_step.sh --task-id task-202612151411 --dry-run   # tête de file
bash scripts/pilot_vague1_rules_dry_run.sh --prefix 2026121514                   # #1,#2,#4,#6
bash scripts/pilot_vague1_metier_dry_run.sh --prefix 2026121514                  # #3,#5
bash scripts/pilot_vague1_six_dry_run.sh --prefix 2026121514                     # les six
```

Checklists par défaut : si présente sur corpus, worksheet signée dans `notes/` (`pilot_vague1_corpus_checklists.py`) ; sinon fixture **générique** / **définition** / **contribution** (`pilot_vague1_next_action.py`).

## Distinction E-15

`pilot_e15_review_six.sh` / `review_step` E-15 : objectif **gate** (souvent `rejeter` + fixture test). Voir `vague1-e15-files-paralleles.md`.

Journal réel : `pilot_vague1_review_step.sh --write` ou append manuel — **humain** uniquement.

## Suite opérateur (sans les ~5 min des six dry-runs)

```bash
bash scripts/pilot_vague1_readonly_suite.sh
bash scripts/pilot_vague1_corpus_checklists_status.sh --markdown
bash scripts/pilot_vague1_readonly_suite.sh --with-six-dry-run --prefix 2026121514
```

Tests pytest lents : `pilot-pytest-e2e-lents.md`.