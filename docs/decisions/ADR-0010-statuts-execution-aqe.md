# ADR-0010 — Statuts à l’exécution de l’AQE

## Statut
Décidé le 17 novembre 2026 : recommandation du guide, reprise après S5.7.

## Contexte
V-KN-06 : une méthode peut-elle s’exécuter si sa fiche n’est pas `validated` ? ADR-0010 proposait stricte vs marquée.

## Décision
**Marquée** pour une fiche `methode`/`formule` non `validated` : le calcul part, l’enveloppe porte `knowledge_ref.status_at_run` et un avertissement.

**Stricte** pour un paramètre critique lié (`parametre_date`, `regle_operationnelle`) : s’il n’est pas `validated`, l’enveloppe est en erreur `PRECONDITION_FAILED` (ADR-0010).

Sans fiche liée, le moteur s’exécute comme avant (pas de `knowledge_ref`).

## Conséquences
- V-KN-06 est tranché dans ce sens.
- L’amorçage vague 1 n’est pas contourné : un K08 non validé bloque s’il est lié.
