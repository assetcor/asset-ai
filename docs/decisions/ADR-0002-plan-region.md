# ADR-0002 — Plan et région

## Statut
Constaté le 16 novembre 2026. Pas une décision de conception supplémentaire.

## Contexte
Le projet de développement `ai project` (`ityvadgchtgwhkzgyyuq`) a été créé dans le tableau de bord Supabase.

## Constat
- Région : `eu-west-1` (Irlande), celle choisie à la création.
- Statut : `ACTIVE_HEALTHY`.
- Moteur : Postgres 17.
- Taille d'instance : non lue ici. Le palier de départ prévu était `micro`.

Le projet de production n'existe pas. Il sera un second projet, avant toute donnée réelle.

## Conséquences
Les migrations de `akb/migrations/` s'appliquent à ce projet de développement. Le plan tarifaire et les sauvegardes restent à relire dans le tableau de bord (V-GV-03).
