# Rapport — `pilot_e15_operator_snapshot`

Étape : une entrée JSON pour l’opérateur (fiche datée dépôt git + E-15 corpus).

Résumé : `operator_e15_snapshot` enchaîne produit + bundle corpus, `gate_blocker` et `playbook_phase` (même rebuild). CLI `pilot_e15_playbook_phase` renvoie ce bloc. Smoke affiche la phase. Parcours **P** : coverage = bundle checks.

Fichiers : `src/asset_ia/product/pilot_e15_operator_snapshot.py`, `scripts/pilot_e15_operator_snapshot.py`, `src/asset_ia/product/pilot_e15_derived.py` (`e15_surfaces_from_public`).

Tests : `test_pilot_e15_derived.py`, e2e snapshot (= bundle checks, = indicateurs 7.6), `test_scripts_pilot_e15_cli.py`. Parcours **Q** : `pilot_hicp` E-15 = bundle. Validées : aucune.