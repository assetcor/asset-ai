# Fin de session agent — outillage pilote (déc. 2026)

L’outillage **lecture seule** et les garde-fous (**verify**, **ecarts**, dry-run, docs) sont livrés.  
**17/12/2026** : gate E-15 **levée** (journal 6/6, cycle daté + écran `2026-12-17` en place).  
Les **« continue »** sans instruction métier **ne relancent plus** l’outillage pilote (gate levée, pytest **1039/16**, `pilot_release_check.sh`). Suite : handoff **`pilot-handoff-publication-kc.md`**, `validated` humain, ou **`pilot-premier-commit-git.md`** sur ordre explicite ; surveillance `expires_on` **2027-01-19**.

## Vérifier l’état (2–3 min)

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_prochaines_actions.sh
bash scripts/pilot_ecarts_e15_check.sh
bash scripts/pilot_vague1_publication_preflight.sh   # avant validated KC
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

- **`pilot_pytest_full.sh`** (18/12) : **1039 passed, 16 skipped** (~39 min) — `ecarts.json` E-15. Quick ≈ **1038/16** (sans e2e six dry-run).

Rapports : `agent-session-pilote-dec2026.md`, `pilote-outillage-bilan-dec2026.md`.