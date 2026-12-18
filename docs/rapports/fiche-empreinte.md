# Rapport — empreinte de paquet à la lecture

Étape : renvoyer sur la fiche la même empreinte que celle affichée à l'écran

Résumé : lire une fiche renvoie l'empreinte de son paquet de revue. Cette empreinte est calculée par la même fonction que l'écran. L'investigation peut la lire. Seul le relecteur peut décider, et une empreinte différente est refusée. Aucune fiche IPCH n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_hicp_pilot.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : l'empreinte lue est celle du paquet et elle figure dans l'écran ; l'investigation lit la même empreinte. Séries relues : récupération, pilote, revue : 12 passés.

Critères d'acceptation :

- Une seule empreinte pour la lecture et l'écran : tenu
- Aucune validation : tenu
- Écran épinglé inchangé : tenu

Pièges traités : citer une empreinte lue qui ne serait pas celle de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
