# Rapport — complément et rejet citent l'empreinte

Étape : exiger l'empreinte du paquet pour un complément et pour un rejet

Résumé : un complément et un rejet exigent l'empreinte du paquet courant, comme la validation. Sans empreinte, la fiche reste en revue. L'empreinte acceptée est conservée sur la fiche lue. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_workflow.py`, `tests/test_kc06.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : complément sans empreinte refusé ; rejet sans empreinte refusé ; rejet avec l'empreinte affichée, empreinte conservée. Suite entière : 653 passés.

Critères d'acceptation :

- Complément sans empreinte refusé : tenu
- Rejet sans empreinte refusé : tenu
- Empreinte acceptée conservée : tenu
- Aucune validation IPCH : tenu

Pièges traités : rouvrir ou rejeter une fiche sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
