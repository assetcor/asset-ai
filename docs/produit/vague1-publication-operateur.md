# Vague 1 — publication KC (après cycle 17/12)

Lecture seule côté agent : **seul un relecteur humain** pose le statut **`validated`** au sens base de connaissances (journal KC **ADR-0025**, pas le journal E-15 `complements` seul). Même avec **six** fiches `validated` KC, le flag **`publishable` pilote** peut rester **false** : brouillon interne / chaîne publication distincte (voir handoff **`pilot-handoff-publication-kc.md`** post 6/6).

## Prérequis (état déc. 2026)

| Contrôle | Attendu | CLI |
|----------|---------|-----|
| Corpus daté | Communiqué + CSV `*__2026-12-17`, écran `revue_file_empreintes_stables_2026-12-17.html` | `verify_hicp_deposited_screen.py` |
| Paramètre daté | `expires_on` **2027-01-19**, source 17/12 | `dated_parametre_ipch.json`, `pilot_vague1_dated_expiry_hint.py` |
| Gate E-15 | Journal **6/6**, `review_queue_remaining: 0` | `pilot_e15_post_dated_verify.sh` → phase **clear** |
| File revue | Vide (replay journal) | `pilot_vague1_priorities.py` |
| Statut rebuild KC | Six fiches **`validated`** (journal KC **6/6**, ADR-0025) ; empreintes figées = écran 17/12 | `pilot_vague1_publication_preflight.py` → `kc_validated_count: 6`, `kc_pending_validation_keys: []` |
| Outillage / tests | `ecarts.json` E-15 **1051/18** quick (24/12) | `pilot_release_check.sh`, `pilot_ecarts_e15_check.sh` |
| Worksheets S5.2 | **6/6** présentes ; **7/7 true** ≠ `validated` KC | `pilot_vague1_corpus_checklists_status.sh` ; détail `vague1-revue-checklists-corpus-etat.md` |

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_vague1_publication_preflight.sh --with-readonly
# JSON seul :
python3 scripts/pilot_vague1_publication_preflight.py | jq '.ready_for_kc_publication_review, .kc_validated_count, .publishable'
python3 scripts/pilot_operator_dashboard.py | python3 -c "import json,sys; print(json.load(sys.stdin)['dashboard_attention'])"
# attendu (déc. 2026, option A) : kc_validated_count 6, publishable false, surveillance jusqu'au cycle 19/01/2027
```

## Ordre suggéré (six fiches)

Reprendre les guides dans l’ordre historique de la file ; pour chaque ligne, le relecteur vérifie checklist **S5.2** (`pilot-checklist-s52-fr.md`) sur le paquet **empreinte courante** (écran 17/12).

| # | Clé | Focus avant `validated` | Guide |
|---|-----|---------------------------|--------|
| 1 | `ck.inflation.biens_hors_energie_label` | Libellé NEIG, cohérence communiqué / glossaire | `vague1-revue-regles.md` |
| 2 | `ck.inflation.classification_break` | Rupture de série / ventilation | idem |
| 3 | `ck.inflation.contribution_to_hicp` | SD sept. 2026, différentiel Ribe, ADR-0024 option A | `vague1-revue-contribution.md` |
| 4 | `ck.inflation.cutoff_september_2026` | Coupure sept. 2026 explicitée | `vague1-revue-regles.md` |
| 5 | `ck.inflation.hicp_euro_area` | Périmètre EA20/EA21, définition | `vague1-revue-definition.md` |
| 6 | `ck.inflation.non_energy_components_label` | Libellé composantes hors énergie | `vague1-revue-regles.md` |

Hors lot « six » mais lié à KC-06 :

| Clé | Note |
|-----|------|
| `ck.inflation.ea_energy_aat_neig_services_2025_2026` | Paramètre daté ; **pas** de journal E-15 ; publication selon règle produit datée (`vague1-revue-dated.md`) |

Candidats thème (hors six) : `no_causality`, `no_recommendation` — `vague1-revue-theme.md` ; ne bloquent pas la clôture métier des six si la spec produit le dit.

## Par fiche — mini procédure relecteur

1. Ouvrir le guide de la ligne (table ci-dessus).
2. Confirmer `packet_hash` = empreinte sur l’écran déposé et dans `pilot_review_journal.jsonl` pour cette clé (ligne `complements` du cycle E-15).
3. Worksheet S5.2 : `python3 scripts/pilot_vague1_corpus_checklists_status.py` (chemins et 7/7 sur corpus déposé) ; recouper chaque `true` avec l’écran — corriger le JSON sur le corpus si besoin (`vague1-revue-checklists-corpus-etat.md`). **Pas** la fixture « tout false » réservée aux tests E-15.
4. Si besoin d’échange : nouveau cycle `complements` + nouvelle version paquet ; **ne pas** valider sur une empreinte obsolète.
5. Décision **`validated`** : acteur **validation** / KC — journal dédié **`notes/pilot_kc_validation_journal.jsonl`** (ADR-0025 option A), **hors** `pilot_review_decision.py` (E-15 : `complements` | `rejeter` seulement). Raccourci : `bash scripts/pilot_kc_validation_step.sh --item-id <clé> --task-id <task-…>` puis `--write` ; ou CLI séparées (ADR-0025).
6. Après chaque validation KC : revérifier `publishable` et l’absence de régression (`pilot_ipch_readonly_suite.sh`).

**Ordre KC (dépendances)** : valider **`ck.inflation.hicp_euro_area`** (fiche **5** du tableau) **avant** **`ck.inflation.contribution_to_hicp`** (fiche **3**) ; sinon `dépendance non résolue`. Les quatre règles (#1, #2, #4, #6) n’ont pas de dépendance entre elles dans le lot six.

## Dry-run (file vide)

Quand `review_queue_remaining == 0`, les scripts batch sortent en OK sans rejouer les dry-run :

- `pilot_vague1_six_dry_run.sh`
- `pilot_vague1_rules_dry_run.sh`
- `pilot_vague1_metier_dry_run.sh`

Pour exercer une fiche **candidate** hors file, utiliser `pilot_vague1_review_step.sh --dry-run` sur la clé concernée si elle réapparaît en `under_review` après une nouvelle version.

## Références

- Hub : `vague1-kc06-operateur.md`
- Index revues : `vague1-revue-index.md`
- E-15 vs KC : `vague1-e15-files-paralleles.md`
- Priorités humaines : `pilot-prochaines-actions-humaines.md`