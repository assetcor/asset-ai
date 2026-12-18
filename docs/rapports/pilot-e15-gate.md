# Rapport — garde-fou `pilot_e15_gate.py`

Étape : distinguer échec preflight strict (code 1) et blocage humain E-15 (code 4).

Résumé : le champ `human_blockers_remaining` est calculé dans `e15_status_from_public` (fiche datée non importable, fiches en revue, lignes journal périmées). `pilot_e15_gate.py` impose `strict_preflight_ok` ; avec `--require-human-clear`, code **4** et stderr JSON `pilot_e15_gate_blocker.v1.json` (`progress` + `next_action`). Aucune décision automatisée.

Fichiers : `contracts/pilot_e15_status.v1.json`, `src/asset_ia/product/pilot_e15_status.py`, `scripts/pilot_e15_gate.py`, `tests/test_pilot_e15_gate.py`, `tests/e2e/test_pilot_e15_gate_deposited.py`.

Tests : unitaires gate + e2e corpus déposé (0 sans flag, 4 avec `--require-human-clear`). Parcours **T** : troisième JSON = `e15_status` autonome. Validées : aucune.