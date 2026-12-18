# ADR-0022 — Journal des décisions de revue pilote IPCH

## Statut
Décidé le 7 décembre 2026.

## Contexte
Le pilote IPCH reconstruit le registre à partir du corpus déposé à chaque rebuild. Sans persistance locale, une décision `knowledge.review.decision` ne survivrait pas au rebuild suivant.

## Décision
- Les décisions humaines de revue sont **append-only** dans `notes/pilot_review_journal.jsonl` à la racine du corpus (`ASSET_IA_CORPUS_ROOT`), une ligne JSON par décision.
- Schéma : `contracts/pilot_review_journal_entry.v1.json` (empreinte `packet_hash` obligatoire, acteur `validation` seul).
- Au rebuild, après ouverture des revues KC-06, le code **rejoue** le journal dans l'ordre ; empreinte périmée → échec explicite.
- Aucune écriture automatique : le script `pilot_review_journal_append.py` ne s'exécute que lorsqu'un humain a validé le message JSON.
- `valider` est **refusé** à l'append et dans `pilot_review_decision_from_corpus` / CLI ; le rejeu ne remplace pas le garde-fou « aucune fiche validated » du rebuild.

## Conséquences
- Les six décisions attendues modifient le corpus déposé (journal), pas le dépôt git.
- Toute mise à jour de l'écran de revue déposé reste un acte humain distinct quand les empreintes changent.