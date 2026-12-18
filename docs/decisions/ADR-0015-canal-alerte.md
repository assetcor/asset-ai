# ADR-0015 — Canal d’alerte

## Statut
Décidé le 18 novembre 2026 par le porteur du projet.

## Contexte
Guide 8.3 : e-mail ou tableau de bord. Le code journalise déjà les incidents.

## Décision
**V1 : journal d’incidents** (`ops/incidents.py`). Pas d’e-mail tant qu’un nouvel ADR ne le décide pas.

## Conséquences
- `Watch` n’envoie pas de message.
- Un canal e-mail exigera secret en variable d’environnement, jamais dans le dépôt.
