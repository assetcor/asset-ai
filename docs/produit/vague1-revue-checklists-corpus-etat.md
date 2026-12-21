# Vague 1 — worksheets S5.2 sur corpus (état opérateur)

Lecture seule. **Ne remplace pas** une `validated` KC (acteur humain).

## Commandes

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_vague1_corpus_checklists_status.sh             # JSON, ~instantané
bash scripts/pilot_vague1_corpus_checklists_status.sh --markdown
python3 scripts/pilot_vague1_publication_relector_brief.py          # table complète (~1 min, rebuild)
```

## Chemins déposés (pilote déc. 2026)

| # | Clé | Fichier `notes/` |
|---|-----|------------------|
| 1 | `ck.inflation.biens_hors_energie_label` | `pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json` |
| 2 | `ck.inflation.classification_break` | `pilot_checklist_complements_classification_break_2026-12-16.json` |
| 3 | `ck.inflation.contribution_to_hicp` | `pilot_checklist_complements_contribution_worksheet_2026-12-15.json` (ADR-0024 A) |
| 4 | `ck.inflation.cutoff_september_2026` | `pilot_checklist_complements_cutoff_september_2026_2026-12-16.json` |
| 5 | `ck.inflation.hicp_euro_area` | `pilot_checklist_complements_hicp_euro_area_2026-12-16.json` |
| 6 | `ck.inflation.non_energy_components_label` | `pilot_checklist_complements_non_energy_components_label_2026-12-15.json` |

Sur le corpus déposé au **21/12/2026** : **six fichiers présents**, chacun **7/7** champs S5.2 à `true`.

## Relecteur

1. Recouper chaque `true` avec l’écran **2026-12-17** et le guide fiche.
2. Si écart : corriger le JSON sur le corpus (humain).
3. Puis `validated` KC fiche par fiche ; `pilot_ipch_readonly_suite.sh` après chaque validation.

Journal E-15 phase **`clear`** : un `--write` `complements` n’est plus le levier de publication ; voir `vague1-publication-relector-parcours.md`.