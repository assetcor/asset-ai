# Rapport — note de revue retirée à la révision

Étape : ne pas reporter la note de revue sur une nouvelle version

Résumé : une révision retire la note de revue. Le nouveau paquet ne la contient pas, et l'écran non plus. L'empreinte change. Les fiches IPCH ne sont pas révisées ni validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : après révision, la note absente du paquet et de l'écran, empreinte différente. Suite entière : 655 passés.

Critères d'acceptation :

- Note absente de la nouvelle version : tenu
- Empreinte changée : tenu
- Aucune validation IPCH : tenu

Pièges traités : laisser une note d'exécution décrire une version qui n'est plus la courante

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
