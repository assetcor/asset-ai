# Vague 1 — revue `ck.inflation.contribution_to_hicp` (brouillon opérateur)

**Statut** : fiche `under_review`, KC-06 **atteint** ; ADR-0024 **option A** enregistrée (2026-12-15, worksheet corpus). Les **transcription_gaps** SD restent visibles au reverify ; `reproductibilite` assumée via checklist déposée.

## 1. Contexte

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_vague1_priorities.py
python3 scripts/pilot_hicp_reverify_deposited_sd.py
python3 scripts/pilot_review_index.py
```

## 2. Feuille checklist (à adapter)

Fichier de départ : `tests/fixtures/pilot_checklist_complements_contribution_worksheet.json`  
Après **ADR-0024 option A** : `tests/fixtures/pilot_checklist_complements_contribution_worksheet_adr0024a.json` ou copie signée sur corpus (`notes/pilot_checklist_complements_contribution_worksheet_2026-12-15.json`).

- `reproductibilite: true` seulement si option A enregistrée (`notes/adr_0024_worksheet.json`) ou gaps corrigés (option B).
- Sens des champs : `pilot-checklist-s52-fr.md`.

Copie le JSON vers un fichier **hors dépôt** ou sur le corpus (`notes/…`) si tu personnalises ; n’commit pas une checklist signée sans revue humaine assumée.

## 3. Dry-run (sans journal)

```bash
bash scripts/pilot_vague1_review_step.sh --item-id ck.inflation.contribution_to_hicp \
  --task-id task-202612151413 --dry-run
# ou : bash scripts/pilot_vague1_metier_dry_run.sh --prefix 2026121514
```

ADR-0024 peut rester **ouvert** pour un dry-run ; `reproductibilite` dans la worksheet tant que SD non tranché.

Dry-run manuel fiche par fiche : `vague1-dry-run-scripts.md` ; `pilot_e15_prepare_decision.py` ne couvre que la tête de file **E-15**, pas une clé arbitraire.

## 4. SD : options

Décision formalisée en attente : **`docs/decisions/ADR-0024-sd-transcription-gaps-pilote.md`**.

```bash
python3 scripts/pilot_vague1_sd_decision_hint.py   # status + gaps + ADR-0024
```

| Option | Action |
|--------|--------|
| A — Accepter | Voir **`adr-0024-procedures.md`** (option A) ; note de revue + checklist assumée. |
| B — Corriger | Voir **`adr-0024-procedures.md`** (option B) ; correction corpus puis reverify. |

L’agent ne modifie pas les chiffres du dépôt SD.