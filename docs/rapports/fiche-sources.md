# Rapport — minimum de sources à la lecture

Étape : renvoyer avec la fiche le même constat de sources que l'écran de revue

Résumé : lire une fiche indique les sources en soutien et si le minimum du niveau est atteint. La méthode IPCH l'atteint parce que son implémentation est vérifiée. Une méthode standard qui n'a qu'une source ne l'atteint pas. Une définition légère avec une source l'atteint. Ce constat ne valide rien. L'écran montrait déjà KC-06. Il n'est pas réécrit, et les empreintes des paquets ne changent pas.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_hicp_pilot.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : méthode vérifiée prête ; définition sans source non prête ; méthode standard à une source non prête ; définition légère à une source prête. Séries relues : récupération, pilote, revue : 12 passés.

Critères d'acceptation :

- Même règle que l'écran : tenu
- Aucune validation : tenu
- Écran et empreintes inchangés : tenu

Pièges traités : afficher le minimum de sources à l'écran et le cacher quand on lit la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
