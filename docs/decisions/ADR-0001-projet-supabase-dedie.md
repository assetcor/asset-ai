# ADR-0001 — Projet Supabase dédié

## Statut
Décidé le 16 novembre 2026 par le porteur du projet.

## Contexte
Asset Play a déjà un projet Supabase. L'AKB a besoin de sa propre base : journal, droits, rapports, vecteurs. Le guide (ADR-0001) proposait un projet séparé ou un schéma dans le projet existant.

## Décision
Un projet Supabase créé exprès pour Asset IA. Aucune table de l'AKB dans le projet d'Asset Play.

Le premier projet est celui de développement. Le projet de production sera un second projet, créé avant toute donnée réelle. Les clés de production ne sont jamais présentes en développement.

## Conséquences
- La migration `akb/migrations/` est la source du schéma. Le CLI Supabase la reprend par des liens dans `supabase/migrations/`.
- Les clés vivent dans l'environnement, jamais dans le dépôt.
- La région et la taille d'instance restent à confirmer à la création (ADR-0002). Réglage prévu : `eu-west-3` (Paris), taille `micro`.
