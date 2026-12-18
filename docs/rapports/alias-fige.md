# Rapport — alias figé hors candidate

Étape : refuser un alias ajouté sur une fiche qui n'est plus candidate

Résumé : un alias ne s'ajoute que sur une candidate. Une fiche en revue ou validée refuse l'ajout, et la liste d'alias ne change pas. Une demande de compléments la ramène en candidate, où un alias peut de nouveau être posé. L'alias homonyme « taux » est enregistré avant la validation. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : alias refusé en revue, accepté après complément, refusé après validation. Suite entière : 650 passés.

Critères d'acceptation :

- Alias refusé hors candidate : tenu
- Complément puis nouvel alias : tenu
- Aucune validation IPCH : tenu

Pièges traités : ajouter un libellé de recherche à une fiche déjà en revue ou validée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
