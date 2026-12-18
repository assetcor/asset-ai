---
name: skill.nouvel_adaptateur_source
description: Ajouter une source externe avec registre, limites lues en base et test de santé, sans clé dans le dépôt.
---

# skill.nouvel_adaptateur_source

À utiliser seulement quand une étape demande un adaptateur de source.

1. Un dossier par source dans `akb/adapters`. Le code lit la source ; il ne stocke pas le document d'étude.
2. Enregistrer la source dans le registre unique `gov_sources` (ADR-0006).
3. Limites, conditions d'usage et fréquence se lisent dans le registre. Rien de cela n'est codé en dur.
4. La clé d'API vient de l'environnement, via le nom documenté dans `.env.example`. Jamais de valeur dans le dépôt ni dans un journal.
5. Un test de santé vérifie que la source répond, et un échec produit un code typé, pas un résultat vide.
6. Les données de joueurs ne partent pas vers cette source.

Si l'URL, le format ou la licence ne figurent pas dans la spécification, s'arrêter et demander.
