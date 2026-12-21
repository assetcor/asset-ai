# Fiche #1 — checklist sur corpus

Fichier :

`$ASSET_IA_CORPUS_ROOT/notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json`

État déposé : voir `vague1-revue-checklists-corpus-etat.md` (relecteur : vérifier les `true` sur l’écran 17/12 avant `validated` KC).

Journal E-15 déjà **`clear`** : append `complements` ci-dessous = workflow historique uniquement si file rouverte :

```bash
bash scripts/pilot_vague1_review_step.sh \
  --task-id task-202612151411 \
  --checklist notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json \
  --write
```

Guide : `vague1-revue-regles.md`, champs : `pilot-checklist-s52-fr.md`.