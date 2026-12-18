# ADR-0003 — Langage et hébergement du service AQE

## Statut
Décidé le 18 novembre 2026 par le porteur du projet.

## Contexte
V-AR-02 / Guide 8.3 : Python en service séparé, ou autre. Le dépôt exécute déjà Python 3.9 et pytest.

## Décision
**Python**, service dans ce dépôt (`src/asset_ia`). Version **3.9** tant qu’un ADR de montée n’est pas signé.

Python 3.9 a atteint la fin de support le **31 octobre 2025** (PEP 596 ; dernière rustine 3.9.25). Aucune bibliothèque de calcul nouvelle n’est ajoutée avant ADR-0018.

## Conséquences
- Les tests et l’enveloppe AQE restent en Python.
- Un changement de langage ou de version majeure exige un nouvel ADR.
