# Rapport — relations sur la fiche lue

Étape : renvoyer les relations avec la fiche, pas une liste vide

Résumé : lire une fiche renvoie ses relations, dans les deux sens. La méthode IPCH lue directement indique qu'elle utilise la définition. La fiche reste non validée. L'écran de revue montrait déjà ces relations. Il n'est pas réécrit, et les empreintes ne changent pas.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une lecture montre `uses` vers la définition et `uses` depuis la méthode. Le pilote vérifie la même relation sur la méthode IPCH, qui n'est pas validée. Séries relues : récupération, pilote, dépréciation : 25 passés.

Critères d'acceptation :

- Relations présentes à la lecture : tenu
- Méthode IPCH non validée : tenu
- Écran et empreintes inchangés : tenu

Pièges traités : afficher les relations à l'écran et les perdre quand on lit la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
