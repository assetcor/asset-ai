# Index — dossiers relecture pilote (déc. 2026)

Tout est **lecture seule** dans le dépôt git ; worksheets / journal / `dated_parametre_ipch.json` = **humain** sauf ordre explicite.

| Document | Contenu |
|----------|---------|
| [`pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md`](pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md) | #1, #6, SD énergie, datée 17/12, décisions restantes |
| [`pilot-revue-synthese-fiches-2-4-5-3-appendix-dec2026.md`](pilot-revue-synthese-fiches-2-4-5-3-appendix-dec2026.md) | #2, #4, #5, #3 (grilles S5.2 résumées) |
| [`pilot-revue-prochaines-etapes-dec2026.md`](pilot-revue-prochaines-etapes-dec2026.md) | Ordre d’exécution, commandes CLI |
| [`../produit/vague1-revue-fiche1-checklist-corpus.md`](../produit/vague1-revue-fiche1-checklist-corpus.md) | Worksheet corpus #1 |
| [`../produit/vague1-revue-fiche6-checklist-corpus.md`](../produit/vague1-revue-fiche6-checklist-corpus.md) | Worksheet corpus #6 |
| [`../produit/vague1-revue-regles.md`](../produit/vague1-revue-regles.md) | Guide règles #1,#2,#4,#6 |
| [`../produit/vague1-revue-definition.md`](../produit/vague1-revue-definition.md) | Guide #5 |
| [`../produit/vague1-revue-contribution.md`](../produit/vague1-revue-contribution.md) | Guide #3 + ADR-0024 |

**Écran** : `$ASSET_IA_CORPUS_ROOT/notes/revue_file_empreintes_stables_2026-11-25.html`

**Vérif rapide** :

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_ecarts_e15_check.sh
python3 scripts/pilot_vague1_dated_expiry_hint.py
bash scripts/pilot_prochaines_actions.sh
```