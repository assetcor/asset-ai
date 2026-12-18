# Files parallèles E-15 et vague 1

Deux **parcours** distincts peuvent cibler la **même** fiche en tête de file.

| Piste | Script | Décision typique | Objectif |
|-------|--------|------------------|----------|
| **E-15 outillage** | `pilot_e15_review_step.sh` | souvent `rejeter` + fixture test | Lever le gate `--require-human-clear` (six lignes journal) |
| **Vague 1 KC-06** | `pilot_vague1_review_step.sh` | `complements` ou `rejeter` **métier** + checklist remplie | Revue S5.2 assumée par le relecteur |

Lecture : `python3 scripts/pilot_operator_dashboard.py` → **`review_queue_head.aligned`** si la prochaine clé E-15 = prochaine clé vague 1.

## Quand les têtes divergent

Rare sur le dépôt courant (ordre `human_actions` = file `under_review`). Si `aligned` est **false** : traiter chaque `next_action` séparément (`pilot_e15_next_action.py` vs `pilot_vague1_next_action.py`).

## Rappels

- Un append journal **ne** pose **pas** `validated`.
- E-15 journal **en pause** : gate code 4 attendu ; vague 1 peut avancer en dry-run sans lever E-15.
- Fiche datée et règles thème : **hors** les deux files à six.

Références : `vague1-revue-index.md`, `pilot-e15-levée-express.md`, `pilot-revue-workflow.md`.