# Statut — vague 1 IPCH et E-15

Lecture seule ; aucune date ni décision inventée par l’agent.

## Socle technique

| Indicateur | État (17/12/2026) |
|------------|-------------------|
| Suite pytest | `pilot_pytest_full.sh` ; ecarts **1041 pass / 16 skip** (18/12/2026) ; `pilot_ecarts_e15_check.sh` |
| Parcours pilote H–Z | `pilot_ipch_readonly_suite.sh` **OK** |
| Outillage E-15 | **Levé** — gate 0, journal 6/6, phase `clear` |

## Blocage publication métier

| Critère | État dépôt courant |
|---------|-------------------|
| `expires_on` fiche datée | **2027-01-19** (`dated_parametre_ipch.json`) |
| Phase playbook | **`clear`** |
| Journal revue E-15 | **6/6** (`complements`) |
| `publishable` pilote | **false** (aucune fiche `validated` KC) |
| `human_blockers_remaining` | **false** |
| File `under_review` | **vide** |

Le journal `complements` **ne** publie **pas** : publication vague 1 = décisions **`validated`** humaines (guide maître / module 3), hors périmètre agent.

Les dry-runs `pilot_vague1_six_dry_run.sh` / `review_step` avec `under_review` **skip** proprement si la file est vide (post-journal).

## Suite opérateur

1. **Publication KC** : selon specs (relecteur humain → `validated` si assumé).
2. **Surveillance datée** : `pilot_vague1_dated_expiry_hint.py` jusqu’à **2027-01-19**.
3. **ADR-0024** : option A documentée ; SD worksheet signée si relecture contribution.

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_ipch_readonly_suite.sh
python3 scripts/pilot_vague1_next_action.py   # action null si file vide
python3 scripts/pilot_kc06_coverage.py
```

## Références

- `docs/produit/pilot-prochaines-actions-humaines.md`
- `docs/produit/vague1-revue-index.md`
- `docs/rapports/pilote-ipch-cloture-outillage.md`