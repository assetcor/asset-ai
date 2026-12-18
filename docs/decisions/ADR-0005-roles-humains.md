# ADR-0005 — Rôles humains et relecteur

## Statut
Décidé le 17 novembre 2026 par le porteur du projet.

## Contexte
Le guide (ADR-0005) proposait : le porteur seul, ou un relecteur de plus. Cela bloque S1.5 et S5.2 (V-KN-01).

## Décision
En V1, **le porteur seul valide**. Les agents proposent ; il statue. La règle « relecteur différent du proposant » est respectée (agent ≠ humain).

Le rôle `reviewer` existe dans le schéma dès S5.1 (`ck_reviews.reviewer`, contrainte `reviewer <> proposer`). Il n’est pas tenu par une seconde personne en V1.

La charge est limitée par la validation proportionnée (`leger` pour les définitions) et une file triée par priorité. Pour des rapports vendus à un client, une seconde personne sera utile sur les fiches `fort` ou `critique`.

## Conséquences
- `validation` (humain) pose `validated` ; `investigation` (agent) ne le pose pas.
- S5.2 peut s’écrire avec un seul relecteur humain.
- S5.3 : écran HTML minimal, ouvert seulement par `validation` (ADR-0012).
