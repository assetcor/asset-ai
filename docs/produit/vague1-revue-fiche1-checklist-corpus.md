# Fiche #1 — checklist sur corpus (brouillon)

Fichier cible (à cocher après revue écran) :

`$ASSET_IA_CORPUS_ROOT/notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json`

Tant que tous les champs S5.2 restent `false`, **ne pas** `--write` sur `review_step`.

Append quand signé :

```bash
bash scripts/pilot_vague1_review_step.sh \
  --task-id task-202612151411 \
  --checklist notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json \
  --write
```

Guide : `vague1-revue-regles.md`, champs : `pilot-checklist-s52-fr.md`.