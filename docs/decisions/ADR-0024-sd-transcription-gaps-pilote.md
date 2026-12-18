# ADR-0024 — Écarts transcription SD énergie sept. 2026 (pilote)

## Statut
**Accepté — option A** (2026-12-15) : worksheet corpus `notes/adr_0024_worksheet.json` ; écarts transcription **non corrigés** sur le dépôt SD du 2026-11-25.

`pilot_vague1_sd_decision_hint.py` conserve `status: decision_pending` tant que `transcription_gap_count` > 0 ; le tag opérateur passe à `sd_adr_0024:accepted_for_pilot` lorsque la worksheet est enregistrée.

## Contexte
`pilot_hicp_reverify_deposited_sd.py` signale deux `transcription_gaps` stables sur **énergie 2026-09** (taux annuel et contribution pp). Le rejeu du contrôle différentiel épinglé reste **identique**. La fiche **`ck.inflation.contribution_to_hicp`** est en revue avec KC-06 atteint sur le dépôt.

## Options (non tranchées par l’agent)

| Id | Option | Conséquence |
|----|--------|-------------|
| A | **Accepter** les valeurs transcrites pour le pilote | Note de revue + checklist (`reproductibilite` assumée) ; pas de modification SD |
| B | **Corriger** la transcription partielle sur le corpus | `transcription_gaps` vide après reverify ; rebuild ; empreintes à revalider |

## Conséquences attendues (après décision)

- Option A : feuille `pilot_checklist_complements_contribution_worksheet.json` ajustée et journal `complements` possible (humain).
- Option B : nouvelle version des preuves SD ; parcours **K** / écran si empreintes écran impactées (humain).

## Lecture seule

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_vague1_sd_decision_hint.py
python3 scripts/pilot_vague1_sd_decision_worksheet_template.py
```

Modèle statique : `docs/produit/adr-0024-worksheet.example.json`.

`status: decision_pending` tant que `transcription_gap_count` > 0.

## Après décision

Procédures pas à pas : **`docs/produit/adr-0024-procedures.md`** (options A / B).

## Références

- `docs/produit/vague1-revue-contribution.md`
- `docs/produit/vague1-kc06-operateur.md`
- `docs/rapports/pilot-hicp-reverify-deposited-sd.md`