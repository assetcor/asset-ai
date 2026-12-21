# Fiche #6 — checklist sur corpus (brouillon opérateur)

Clé : `ck.inflation.non_energy_components_label`  
Grille agent : `docs/rapports/pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md` §B.

Fichier sur corpus (l’agent ne l’écrit pas sans ordre) :

`$ASSET_IA_CORPUS_ROOT/notes/pilot_checklist_complements_non_energy_components_label_2026-12-15.json`

État déposé : `vague1-revue-checklists-corpus-etat.md`.

Schéma : mêmes 7 champs que `contracts/pilot_review_checklist.v1.json` (voir `pilot-checklist-s52-fr.md`).

Append quand signé :

```bash
bash scripts/pilot_vague1_review_step.sh \
  --item-id ck.inflation.non_energy_components_label \
  --task-id task-202612151416 \
  --checklist notes/pilot_checklist_complements_non_energy_components_label_2026-12-15.json \
  --write
```

Guide règles : `vague1-revue-regles.md` (ligne fiche #6).