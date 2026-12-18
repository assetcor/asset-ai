# Rapport — contrôles épinglés à la lecture

Étape : renvoyer avec la méthode les empreintes déjà affichées à l'écran

Résumé : lire la méthode IPCH renvoie l'empreinte de son cas de référence et celle du contrôle différentiel. Ce sont les mêmes empreintes que l'écran de revue. La définition n'a pas ces contrôles. Aucun résultat chiffré n'est ajouté. La méthode reste non validée. L'écran n'est pas réécrit, et les empreintes des paquets ne changent pas.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_hicp_pilot.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : les empreintes lues sur la méthode sont celles de l'écran ; la définition n'en a pas ; une fiche sans contrôle renvoie une liste vide. Séries relues : récupération, pilote, revue : 12 passés.

Critères d'acceptation :

- Empreintes de la méthode identiques à l'écran : tenu
- Définition sans contrôle : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : afficher les empreintes à l'écran et les cacher quand on lit la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
