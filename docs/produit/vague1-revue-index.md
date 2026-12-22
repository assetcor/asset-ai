# Vague 1 — index des revues (six fiches)

Lecture seule. Ordre file pilote : `pilot_vague1_priorities.py` (vide post-E-15) ; campagne publication KC : ordre des six fiches dans `vague1-publication-operateur.md` / `pilot_vague1_publication_relector_brief.py`. **Aucune** `validated` par l’agent.

| # | Clé | Type | Guide / focus |
|---|-----|------|----------------|
| 1 | `ck.inflation.biens_hors_energie_label` | règle | **[revue règles #1,#2,#4,#6](vague1-revue-regles.md)** |
| 2 | `ck.inflation.classification_break` | règle | idem |
| 3 | `ck.inflation.contribution_to_hicp` | méthode | **[revue détaillée](vague1-revue-contribution.md)** — SD sept. 2026, différentiel Ribe |
| 4 | `ck.inflation.cutoff_september_2026` | règle | **[revue règles](vague1-revue-regles.md)** |
| 5 | `ck.inflation.hicp_euro_area` | définition | **[revue](vague1-revue-definition.md)** — EA20/EA21, manuel + glossaire BCE |
| 6 | `ck.inflation.non_energy_components_label` | règle | **[revue règles](vague1-revue-regles.md)** |

Hors file à six :

| Clé | Note |
|-----|------|
| `ck.inflation.ea_energy_aat_neig_services_2025_2026` | **[revue datée](vague1-revue-dated.md)** — KC-06 OK ; `expires_on` **2027-01-19** ; pas de journal E-15 |
| `ck.inflation.no_causality` | **[revue thème](vague1-revue-theme.md)** — KC-06 **non** |
| `ck.inflation.no_recommendation` | **[revue thème](vague1-revue-theme.md)** — idem |

## CLI commune

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_vague1_priorities.py
python3 scripts/pilot_vague1_next_action.py        # fiche #1 + guides + hints CLI
python3 scripts/pilot_vague1_dated_expiry_hint.py   # fiche datée hors file
python3 scripts/pilot_review_decision.py --item-id <clé> --decision {complements,rejeter} \
  --task-id task-… --checklist <fichier.json>
python3 scripts/pilot_review_journal_append.py --dry-run --message <message.json>
```

Checklist : `pilot-checklist-s52-fr.md` ; exemple méthode : `tests/fixtures/pilot_checklist_complements_contribution_worksheet.json`.

## E-15 vs vague 1

Guides : **`vague1-e15-files-paralleles.md`**, **`vague1-dry-run-scripts.md`** (convention `task-id`).

| Commande | Rôle |
|----------|------|
| `bash scripts/pilot_e15_review_step.sh --task-id task-… --dry-run` | Piste E-15 (gate) |
| `bash scripts/pilot_vague1_review_step.sh --task-id task-… --dry-run` | Piste revue KC-06 |
| `bash scripts/pilot_vague1_rules_dry_run.sh` | 4 règles |
| `bash scripts/pilot_vague1_metier_dry_run.sh` | définition + contribution |
| `bash scripts/pilot_vague1_six_dry_run.sh` | les six fiches |
| `python3 scripts/pilot_operator_dashboard.py` | `review_queue_head.aligned` + `dashboard_attention` |

- **E-15 gate** : six append journal — `pilot-e15-levée-express.md`.
- **Vague 1** : checklist S5.2 et sens métier assumé par le relecteur.

Les deux peuvent être menés séparément ; un journal `complements` **ne** valide **pas** une fiche.

## Cartographie

Index global des guides produit : **`pilot-produit-index.md`**.