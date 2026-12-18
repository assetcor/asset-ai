# ADR-0006 — Registre unique des sources

## Statut
Décidé le 18 novembre 2026 par le porteur du projet.

## Contexte
Guide 8.3 : `gov_sources` ou `ar_sources` séparé. Le code et les migrations utilisent déjà `gov_sources`.

## Décision
**Un seul registre : `gov_sources`.** Pas de table `ar_sources`.

## Conséquences
- Module 2 lit et écrit `gov_sources`.
- Un second registre exige un nouvel ADR.
