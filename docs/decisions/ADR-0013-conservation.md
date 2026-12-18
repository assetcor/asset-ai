# ADR-0013 — Conservation : journal, exécutions, instantanés

## Statut
Décidé le 18 novembre 2026 par le porteur du projet.

## Contexte
V-GV-05 / V-AR-08. Aucune durée chiffrée n’est inventée.

## Décision
**Pas de purge en V1.** Les objets publiés restent immuables.

- Alerte d’occupation si un **plafond en octets** est fourni (variable d’environnement) et que l’usage mesuré l’atteint. Sans plafond ni mesure : `INSUFFICIENT_DATA`, pas de chiffre inventé.
- Une purge n’a lieu que par **décision écrite** ultérieure (nouvel ADR), pas par un agent.

## Conséquences
- Instantanés `sds-*`, journal, exécutions : conservés.
- Plan gratuit saturé : incident `storage_occupancy`, pas de suppression automatique.
