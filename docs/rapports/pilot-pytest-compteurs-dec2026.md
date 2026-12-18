# Rapport — compteurs pytest pilote (déc. 2026)

Étape : après extension outillage vague 1 (e2e dry-run, dashboard, ADR-0024 template).

Résumé : **1057** collectés. **18/12/2026** — `pilot_pytest_full.sh` **1041 passed, 16 skipped** en **2331 s** (~39 min). Réf. ecarts E-15 = **1041/16** (packet index + release_check). Quick ≈ full −1 e2e `six_dry_run`. Scripts `pilot_release_check.sh`, logs + `EXIT` dans `.pytest-*-last.log`.

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_pytest_quick.sh    # sans e2e six dry-run
bash scripts/pilot_pytest_full.sh     # complet
```

Reporter la dernière ligne pytest dans le champ `code` de l’écart **E-15** (ou recopier `suggested_code` après gate 0) :

```bash
export PILOT_ECART_SUITE_NOTE="1022 pass / 5 skip (pytest full, corpus déposé déc. 2026)"
python3 scripts/pilot_e15_ecart_code_hint.py
```

Fichiers : `scripts/pilot_pytest_quick.sh`, `pilot_ecarts_e15_check.sh`, `pilot-pytest-e2e-lents.md`.

Tests : mesure `pilot_pytest_full.sh` ci-dessus. Validées : aucune (revue humaine).

Questions : aucune.