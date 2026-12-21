# Tags `human_attention` (vague 1)

Issus de `pilot_vague1_operator_snapshot.py` → champ **`human_attention`**. Lecture seule ; **aucune** action automatique sur le corpus.

| Tag | Signification | Doc / CLI |
|-----|----------------|-----------|
| `dated_expiry:missing` | `expires_on` produit absent ou incomplet | `dated_parametre_ipch.md`, `pilot_dated_parametre_status.py` |
| `dated_expiry:alert` | ≤ 3 jours UTC avant `expires_on` | `vague1-dated-expiry-operateur.md`, `pilot_vague1_dated_expiry_hint.py` |
| `dated_expiry:past_due` | `expires_on` dépassée | idem + renouvellement **humain** (source primaire) |
| `sd_adr_0024:decision_pending` | `transcription_gaps` SD > 0, pas de worksheet corpus | `ADR-0024`, `pilot_vague1_sd_decision_hint.py`, `vague1-revue-contribution.md` |
| `sd_adr_0024:accepted_for_pilot` | Gaps > 0 et `notes/adr_0024_worksheet.json` avec `accept_for_pilot` | Worksheet + `adr-0024-procedures.md` (option A) |
| `e15_journal:pending` | décisions revue pilote non journalisées | `pilot-e15-levée-express.md`, `pilot_e15_progress.py` |
| `kc_publication:worksheets_missing` | worksheet S5.2 absente sur corpus (une fiche ou plus) | `vague1-revue-checklists-corpus-etat.md`, `pilot_vague1_corpus_checklists_status.sh` |
| `kc_publication:worksheets_incomplete` | présente mais pas 7/7 `true` | idem |
| `kc_publication:worksheets_s52_complete` | 6/6 worksheets 7/7 `true` — **≠** `validated` KC | `vague1-publication-operateur.md` |

## Tags `dashboard_attention` (E-15 + vague 1)

Produits par `pilot_operator_dashboard.py` : tous les tags vague 1 ci-dessus, plus si `human_blockers_remaining` :

| Tag | Signification | Doc |
|-----|----------------|-----|
| `e15_playbook:dated_fiche` | Fiche datée produit incomplète | `dated_parametre_ipch.md` |
| `e15_playbook:review_decision` | Décisions revue à journaliser | `pilot-e15-levée-express.md` |
| `e15_playbook:journal_stale` | Lignes journal périmées | `pilot-revue-workflow.md` |

Phase **`clear`** : pas de tag `e15_playbook:*`.

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_vague1_operator_snapshot.py | python3 -c "import json,sys; print(json.load(sys.stdin)['human_attention'])"
python3 scripts/pilot_operator_dashboard.py | python3 -c "import json,sys; v=json.load(sys.stdin)['vague1']; print(v['corpus_checklists_s52'], v['human_attention'])"
python3 scripts/pilot_operator_dashboard.py
```