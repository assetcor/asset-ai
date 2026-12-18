# ADR-0024 — procédures opérateur (après décision)

**Prérequis** : décision humaine tranchée ; worksheet enregistrée sur le corpus : **`notes/adr_0024_worksheet.json`** (schéma `pilot_adr_0024_worksheet_record.v1.json`). Modèle CLI : `pilot_vague1_sd_decision_worksheet_template.py`. L’agent **n’écrit** pas le corpus SD sans ordre explicite.

## Option A — Accepter pour le pilote

1. Noter la justification (arrondi / transcription manuelle) dans la worksheet / note revue.
2. Adapter la checklist contribution (`reproductibilite: true` seulement si tu l’assumes).
3. Dry-run puis revue métier : `bash scripts/pilot_vague1_review_step.sh --item-id ck.inflation.contribution_to_hicp --task-id task-… --decision complements --write` **uniquement** si journal assumé.
4. Mettre à jour ADR-0024 statut **Accepté** (humain) ; `pilot_vague1_sd_decision_hint.py` restera en `decision_pending` tant que les gaps existent sur le dépôt — documenter l’acceptation dans la note.

## Option B — Corriger le dépôt SD

1. Corriger la transcription partielle sur le corpus (`sd/hicp_ea_…_PARTIEL.csv` ou source documentée).
2. `python3 scripts/pilot_hicp_reverify_deposited_sd.py` → `transcription_gaps: []`.
3. Rebuild pilote ; écran / `SCREEN_DIGESTS` si empreintes changent.
4. ADR-0024 **Accepté** (option B) ; hint SD → `status: clear`.

Références : `ADR-0024-sd-transcription-gaps-pilote.md`, `vague1-revue-contribution.md`.