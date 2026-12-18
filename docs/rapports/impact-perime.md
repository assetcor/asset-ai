# Rapport — analyse d'impact périmée

Étape : refuser une validation dont l'analyse d'impact ne compte plus les mêmes dépendances

Résumé : une dépendance ajoutée pendant la revue d'une version révisée est ajoutée à l'analyse, et la fiche qui dépend entre dans la file. Valider avec une liste qui ne correspond plus au graphe est refusé, code KC-15. La fiche reste en revue. Les fiches IPCH du corpus sont en version 1, sans analyse d'impact : leur écran et leurs empreintes ne changent pas. Aucune n'est validée.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_revalidation.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une seconde méthode met l'analyse à jour ; une liste raccourcie est refusée. Séries relues : revalidation, propagation, AQE, parcours F, dépréciation, pilote : 44 passés.

Critères d'acceptation :

- Analyse mise à jour quand une dépendance est ajoutée : tenu
- Refus si la liste ne correspond plus : tenu
- Écran IPCH inchangé, aucune validation : tenu

Pièges traités : valider une révision en oubliant une dépendance ajoutée ensuite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
