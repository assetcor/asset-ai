# Vague 1 — revue `ck.inflation.hicp_euro_area` (brouillon opérateur)

**Statut** : fiche `under_review`, KC-06 **atteint** (seuil sources sur dépôt). Pas de sujet SD `transcription_gaps` direct sur cette définition. Aucune décision par l’agent.

## Points de lecture (écran / paquet)

- Composition évolutive **EA20 → EA21** (communiqué 2026-11-18 en contexte, sans recopier de taux).
- Manuel Eurostat (page produit + extrait) et glossaire BCE **sans texte stocké** — licences et paliers à relire.
- Limites : définition, pas prévision, pas causalité (`theme.json`).

## CLI

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_vague1_review_step.sh --item-id ck.inflation.hicp_euro_area \
  --task-id task-202612151415 --dry-run
# ou avec la méthode : bash scripts/pilot_vague1_metier_dry_run.sh --prefix 2026121514
python3 scripts/pilot_review_index.py
```

La fixture `pilot_checklist_complements_definition_worksheet.json` est un **brouillon tout à true** : à **décocher** champ par champ si l’écran ne le justifie pas (`pilot-checklist-s52-fr.md`).

Dépendance aval : la **méthode** `contribution_to_hicp` **utilise** cette définition ; sa validation métier ultérieure suppose une définition stable ou versionnée.

Références : `vague1-revue-index.md`, `vague1-candidates.md` (ligne définition).