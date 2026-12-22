# Vague 1 — revue des règles d’affichage (#1, #2, #4, #6)

Brouillon opérateur ; **aucune** décision posée. KC-06 **atteint** sur le dépôt. Post-E-15 (gate **clear**) : statut rebuild **`candidate`** pour les quatre règles ci-dessous ; worksheets signées sur corpus (`vague1-revue-checklists-corpus-etat.md`). Checklist générique tests : `tests/fixtures/pilot_checklist_complements_generic_worksheet.json`.

| # | Clé | À relire sur l’écran |
|---|-----|----------------------|
| 1 | `ck.inflation.biens_hors_energie_label` | Agrégat d’**affichage** ; ≠ inflation hors énergie Eurostat ; détail ATC + biens ind. HE obligatoire |
| 2 | `ck.inflation.classification_break` | Rupture **signalée**, pas lissée ; communiqués déc. 2025 / fév. / mars 2026 en contexte |
| 4 | `ck.inflation.cutoff_september_2026` | Sept. 2026 inclus ; **octobre** flash exclu ou provisoire (annonce 16 oct. 2026) |
| 6 | `ck.inflation.non_energy_components_label` | Somme **trois** contributions hors énergie ; ≠ libellé Eurostat « All-items excluding: energy » |

## Une fiche (file courante)

```bash
bash scripts/pilot_vague1_review_step.sh --task-id task-202612151411 --dry-run   # défaut dry-run
# task-id : motif task-[0-9]{4,12} (voir src/asset_ia/ids.py)
# append réel (humain) : … --write
```

Checklist : worksheets signées sur corpus — état et chemins : `vague1-revue-checklists-corpus-etat.md` ; fiche #1 : `vague1-revue-fiche1-checklist-corpus.md`.

## Dry-run des quatre règles (une commande)

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_vague1_rules_dry_run.sh --prefix 2026121514
```

Équivalent manuel (checklist générique) : voir historique git ou `pilot_review_decision.py` + `journal_append --dry-run` fiche par fiche.

Décision **`complements`** ici = modèle de workflow uniquement ; le relecteur choisit `rejeter` ou une checklist remplie.

Références : `theme.json`, `vague1-revue-index.md`, `pilot-checklist-s52-fr.md`.