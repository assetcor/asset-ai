# Tests e2e lents (pilote / vague 1)

À lancer avec `ASSET_IA_CORPUS_ROOT` pointant vers le corpus IPCH **déposé**.

| Test | Durée indicative | Sujet |
|------|------------------|--------|
| `tests/e2e/test_pilot_vague1_six_dry_run_deposited.py` | ~5 min | `pilot_vague1_six_dry_run.sh` ×6 |
| `tests/e2e/test_pilot_vague1_rules_dry_run_deposited.py` | ~3 min | 4 règles |
| `tests/e2e/test_pilot_vague1_metier_dry_run_deposited.py` | ~2 min | contribution + définition |
| `tests/e2e/test_pilot_vague1_review_step_deposited.py` | ~1 min | une fiche |
| `tests/e2e/test_pilot_ipch_readonly_suite_deposited.py` | ~2 min | suite quotidienne IPCH |

Suite complète : `bash scripts/pilot_pytest_full.sh` (~**25–40 min**, **1041/16**) — écrit `.pytest-full-last.log` et `EXIT:…`. Long blocage possible ~6 % (1er e2e lourd).

**Quick officiel** : `bash scripts/pilot_pytest_quick.sh` (~**1049/16**, mesure 21/12/2026) — `.pytest-quick-last.log`. Écart **E-15** documente le dernier quick ; re-mesure **full** avant tag si souhaité.

`--no-log` : sortie directe (CI) ; sinon le script **propage le code retour** pytest (contrairement à `pytest | tee | tail`).

Sous-ensemble post-E-15 (~3 min) : `bash scripts/pilot_post_e15_e2e_key.sh`.

macOS : la commande GNU `timeout` est absente ; plafond mur → `brew install coreutils` puis `gtimeout …`.

Exclure les lents (manuel) :

```bash
python3 -m pytest -q --ignore=tests/e2e/test_pilot_vague1_six_dry_run_deposited.py
```

Contrôle opérateur sans pytest long : `bash scripts/pilot_vague1_readonly_suite.sh`.