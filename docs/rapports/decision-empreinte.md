# Rapport — empreinte obligatoire dans la décision

Étape : refuser une décision par message qui ne cite pas l'empreinte du paquet

Résumé : le message `knowledge.review.decision` exige l'empreinte affichée. Sans empreinte, le message est refusé. Avec une autre empreinte, la décision est refusée et la fiche reste en revue. L'empreinte acceptée est conservée sur la revue et dans le journal. Les fiches IPCH ne sont pas validées par ce contrôle. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `contracts/knowledge_review_decision.v1.json`, `src/asset_ia/akb/knowledge/interface.py`, `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_workflow.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : message sans empreinte refusé ; empreinte fausse refusée ; empreinte juste conservée. Séries relues : workflow, révision du pilote, catalogue des messages : 13 passés.

Critères d'acceptation :

- Empreinte obligatoire dans le message : tenu
- Empreinte fausse refusée : tenu
- Empreinte acceptée journalisée : tenu
- Aucune validation IPCH : tenu

Pièges traités : valider par message sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
