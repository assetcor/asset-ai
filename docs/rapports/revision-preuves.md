# Rapport — preuves reportées à la révision

Étape : la nouvelle version garde les liens de preuve déjà posés

Résumé : réviser une fiche crée une version majeure et la remet en revue. Les liens de l'ancienne version restent en place. Les mêmes cibles sont reliées à la nouvelle version. Aucune preuve n'est inventée : une fiche sans lien reste sans lien. La méthode qui utilise la définition revient dans la file. Rien n'est validé. L'écran IPCH déposé n'est pas modifié.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_revalidation.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : les deux versions d'une définition révisée citent le même document. Séries relues : revalidation, pilote, propagation, AQE, parcours F : 28 passés.

Critères d'acceptation :

- Ancienne et nouvelle version citent la même cible : tenu
- Fiche IPCH sans preuve reste sans preuve : tenu
- Aucune validation des fiches IPCH : tenu

Pièges traités : perdre les preuves au moment de la révision ; en inventer

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte de l'écran stable

Questions : aucune

Décisions à documenter (ADR) : aucune
