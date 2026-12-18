# Rapport — `pilot_pytest_quick.sh` (18/12/2026)

Étape : alignement e2e corpus **post-E-15** + garde `ecarts.json` E-15.

Résumé : **1029 passed, 16 skipped** en **1677 s** (~28 min) sur `ASSET_IA_CORPUS_ROOT` déposé. Périmètre = suite complète sauf `test_pilot_vague1_six_dry_run_deposited` (**1045** tests). Compteurs recopiés dans `docs/specs/ecarts.json` (E-15) ; `pilot_ecarts_e15_check.sh` **OK**.

Correctifs notables :

- `tests/e2e/pilot_deposited_helpers.py` + e2e/parcours dynamiques (file vide, gate `clear`, `expires_on` produit).
- `test_pilot_e15_progress_journal_replay.py` : `preflight_public_from_build` sur fixture `tmp_path`.
- Orchestrateur/collect : `pilot_governance()` + `pilot_collected_at()` (parcours M/P/Q/W/surveillance).

Écarts : `publishable` pilote **false** ; **aucune** fiche `validated` KC.

**Addendum même jour** : `pilot_pytest_full.sh` → **1030 passed, 16 skipped** en **1314 s** (~22 min) ; compteurs officiels ecarts E-15 = **1030/16** (quick **1029/16** sans e2e `six_dry_run_deposited`).

**Addendum (publication preflight)** : quick **1031/16** en **1365 s** (~23 min) ; full **1032/16** en **1486 s** (~25 min).

**Addendum (release_check + scripts)** : full **1039/16** en **2314 s** (~39 min) après correctif bash macOS. ecarts E-15 = **1039/16**. Routine : `pilot_release_check.sh`.

Suite humaine : **`docs/produit/vague1-publication-operateur.md`**.