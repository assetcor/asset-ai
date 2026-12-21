# Fin de session agent — outillage pilote (déc. 2026)

L’outillage **lecture seule** et les garde-fous (**verify**, **ecarts**, dry-run, docs) sont livrés.  
**17/12/2026** : gate E-15 **levée** (journal 6/6, cycle daté + écran `2026-12-17` en place).  
Outillage pilote + **commit initial `f979caa`** livrés. **21/12/2026** : worksheets S5.2 corpus (`pilot_vague1_corpus_checklists_status`), tags dashboard KC, ecarts **1049/16** quick — commits **`02d15ca`**, **`a7f74b9`**. Suite humaine : **`pilot-handoff-publication-kc.md`** (`validated` KC) ; push remote sur demande ; surveillance `expires_on` **2027-01-19**.

## Vérifier l’état (2–3 min)

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_prochaines_actions.sh
bash scripts/pilot_ecarts_e15_check.sh
bash scripts/pilot_release_check.sh
bash scripts/pilot_vague1_corpus_checklists_status.sh --markdown   # worksheets S5.2 (≠ validated KC)
```

## Instructions qui relancent l’agent utilement

| Tu écris | Agent peut |
|----------|------------|
| **`SD option A`** | Procédure A, checklist contribution, **pas** d’écriture SD |
| **`SD option B`** | Procédure B, **uniquement** si tu ordonnes correction corpus |
| **`append journal E-15`** + préfixe + confirmation | Parcours E-15 gate (humain confirme append) |
| **`dry-run …`** + fiche / `task-id` | Enchaîne scripts existants, pas d’append sans `--write` explicite |
| **Nouvelle règle / écart specs** | Reprendre guide maître + étape specs |

## Pytest

- **`pilot_pytest_full.sh`** (18/12) : **1041 passed, 16 skipped** (~39 min) — `ecarts.json` E-15. Quick ≈ **1040/16** (sans e2e six dry-run).

Rapports : `agent-session-pilote-dec2026.md`, `pilote-outillage-bilan-dec2026.md`.