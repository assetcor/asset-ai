# Rapport — niveau et relecteur à la lecture

Étape : renvoyer le niveau de validation, le proposant et le relecteur avec la fiche

Résumé : lire la méthode IPCH indique le niveau standard, le proposant investigation et le relecteur validation. Lire la définition indique le niveau léger. Elle n'a pas de relecteur désigné tant qu'elle n'est pas en revue. Aucune des deux n'est validée. L'écran montrait déjà ces rôles. Il n'est pas réécrit, et les empreintes des paquets ne changent pas.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_hicp_pilot.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : niveau, proposant et relecteur de la méthode ; niveau léger et relecteur absent sur une fiche non soumise. Séries relues : récupération, pilote, revue : 12 passés.

Critères d'acceptation :

- Niveau et acteurs lus sur la fiche : tenu
- Aucune validation : tenu
- Écran et empreintes inchangés : tenu

Pièges traités : afficher le relecteur à l'écran et le cacher quand on lit la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
