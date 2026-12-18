---
name: skill.migration_base
description: Écrire une migration SQL nouvelle, avec contrôle de lignes, sans modifier une migration déjà posée.
---

# skill.migration_base

À utiliser seulement quand une étape demande une migration.

1. Ajouter un nouveau fichier dans `akb/migrations`. Ne pas éditer un fichier déjà appliqué.
2. Chaque table est créée avec le contrôle de lignes activé et au moins une politique. Une table sans politique ne passe pas.
3. Les vocabulaires fermés sont des contraintes `CHECK`. Ajouter une valeur est une nouvelle migration.
4. Une migration du journal d'événements préserve la chaîne d'empreintes.
5. Aucun secret, aucune donnée de joueur dans le SQL ou les commentaires.
6. Le test d'acceptation couvre la politique et le refus d'un accès non prévu.

Les définitions de tables des modules AKB ne sont pas dans ce skill. Les lire dans `docs/specs` avant d'écrire le SQL. Si le fichier manque, s'arrêter.
