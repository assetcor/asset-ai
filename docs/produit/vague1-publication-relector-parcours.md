# Vague 1 — parcours relecteur KC (déc. 2026)

Lecture seule. **Aucune** `validated` par l’agent. Empreintes = `SCREEN_DIGESTS` du rebuild pilote (écran **2026-12-17**) ; à recouper avec le journal E-15 via `pilot_vague1_publication_packet_index.py`.

## Entrée

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_release_check.sh
python3 scripts/pilot_vague1_publication_relector_brief.py   # table à jour depuis le corpus
```

Hub : `pilot-handoff-publication-kc.md`, détail `vague1-publication-operateur.md`.

## Six fiches (ordre)

| # | Clé | Empreinte (écran 17/12) | Guide | Focus relecture |
|---|-----|---------------------------|--------|------------------|
| 1 | `ck.inflation.biens_hors_energie_label` | `4264938a…78a7c0` | `vague1-revue-regles.md` #1 | NEIG affichage ; worksheet corpus fiche 1 |
| 2 | `ck.inflation.classification_break` | `51fa729e…1b8c27` | `vague1-revue-regles.md` #2 | Rupture signalée ; déc.25 / fév. / mars 26 |
| 3 | `ck.inflation.contribution_to_hicp` | `ebc428b0…9563c` | `vague1-revue-contribution.md` | SD sept.26 ; ADR-0024 **A** ; 2 gaps |
| 4 | `ck.inflation.cutoff_september_2026` | `8b467086…d5e46` | `vague1-revue-regles.md` #4 | Sept.26 inclus ; flash oct.26 |
| 5 | `ck.inflation.hicp_euro_area` | `273f5892…27e73a` | `vague1-revue-definition.md` | EA20→EA21 ; définition stable pour contribution |
| 6 | `ck.inflation.non_energy_components_label` | `90f16e88…e709` | `vague1-revue-regles.md` #6 | Trois contributions ; ≠ libellé Eurostat |

Après **chaque** `validated` KC : `bash scripts/pilot_ipch_readonly_suite.sh`.

Validation KC (append corpus) : `bash scripts/pilot_kc_validation_step.sh --item-id <clé> --task-id <task-…>` puis `--write` (ADR-0025).

Checklist champs : `pilot-checklist-s52-fr.md`. Worksheets déposées : `vague1-revue-checklists-corpus-etat.md` (colonne dans `pilot_vague1_publication_relector_brief.py`).

## Fiche datée (hors six)

| Clé | Note |
|-----|------|
| `ck.inflation.ea_energy_aat_neig_services_2025_2026` | `candidate` ; `expires_on` **2027-01-19** ; `vague1-revue-dated.md` |

## Thème (hors six, non bloquant)

`no_causality`, `no_recommendation` — `vague1-revue-theme.md`.

## Pytest / ecarts (référence)

`ecarts.json` E-15 : **1049/16** quick (21/12/2026). Relancer `pilot_pytest_quick.sh` / `pilot_pytest_full.sh` après changement de tests.