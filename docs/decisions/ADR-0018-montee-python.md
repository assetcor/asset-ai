# ADR-0018 — Montée de version Python (plan)

## Statut
Décidé le 18 novembre 2026 par le porteur du projet. **La version cible n’est pas choisie.**

## Contexte
ADR-0003 fige Python 3.9. Fin de vie : 31 octobre 2025 (PEP 596, python.org, dernière rustine 3.9.25).

## Décision
Avant d’ajouter une bibliothèque de calcul (numpy, pandas, etc.) : signer un ADR qui nomme la version cible et le plan de tests.

Jusque-là : rester sur 3.9, bibliothèque standard et dépendances déjà posées.

## Conséquences
- L’IA de code ne choisit pas 3.11 / 3.12 / 3.13.
- `requirements` : pas de nouvelle lib de calcul sans cet ADR cible.
