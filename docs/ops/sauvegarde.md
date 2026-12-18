# Procédure de sauvegarde et restauration — S10.2 / Guide 7.3

## Périmètre moteur (testé)

Dump / restauration de `EventLog` (`dump_journal` / `restore_journal`) et des blobs Library (`dump_blobs` / `restore_blobs`). Après restauration, `verify()` de la chaîne d’empreintes est obligatoire. Un dump altéré est refusé (`PRECONDITION_FAILED`).

Ordre de reprise (Guide 7.3) : base → politiques → journal → registres → fichiers → adaptateurs → agents.

Les fichiers sont sauvegardés à part ; leurs SHA-256 sont dans le dump.

## Hors moteur (non testé ici)

Fréquence : **non définie** (V-GV-03). Catalogue : `contracts/recovery_7_3.v1.json`.

Plan, localisation, PITR et pgvector du projet Supabase : **V-GV-03**, à relire dans le tableau de bord (ADR-0002). Aucune fréquence inventée. Rétention : ADR-0013 ouverte.

Le projet de production n’existe pas encore ; un test de restauration hébergée se fera sur un projet de test avant toute donnée réelle.

## Interdits

Pas de secret dans un dump. Pas de données de joueurs dans les journaux. Pas d’écrasement d’une empreinte de fichier.
