# ADR-0012 — Interface de revue des connaissances

## Statut
Décidé le 17 novembre 2026 : recommandation du guide, reprise après S5.2.

## Contexte
V-KN-02 : écran dédié, tableau de bord de base, ou autre. Cela bloque S5.3.

## Décision
**Écran HTML minimal**, généré localement (même famille que les rendus Asset Play). Pas de tableau de bord Supabase, pas d’application déployée, pas d’appel de modèle.

- File : `under_review` puis `candidate`, triée par niveau (`critique` = 1 … `leger` = 4).
- Paquet : énoncé, preuves versionnées, checklist à sept critères **décochés**.
- La page est une **donnée** (invariant 9). Elle ne pose pas `validated`.
- Seul l’acteur `validation` l’ouvre (ADR-0005).

## Conséquences
- `knowledge.get` / recherche : S5.4.
- Pas de `db-push` pour cet écran.
