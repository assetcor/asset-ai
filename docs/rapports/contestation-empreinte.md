# Rapport — contestation et dépréciation citent l'empreinte

Étape : exiger l'empreinte du paquet pour contester ou déprécier

Résumé : une contestation et une dépréciation exigent l'empreinte du paquet courant. Sans empreinte, le statut ne change pas. L'empreinte acceptée est conservée. Le seul changement de statut n'est pas signalé comme un écart de contenu. Un motif manquant reste refusé avant cette exigence. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/akb/knowledge/interface.py`, `contracts/knowledge_contest.v1.json`, `contracts/knowledge_deprecate.v1.json`, `tests/test_knowledge_deprecate.py`, `tests/test_knowledge_retrieval.py`, `tests/test_aqe_knowledge.py`, `tests/test_p58_propagate.py`, `tests/test_s76_catalog.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : contestation sans empreinte refusée ; dépréciation sans empreinte refusée ; empreinte acceptée conservée, sans faux écart de contenu. Suite entière : 654 passés.

Critères d'acceptation :

- Contestation sans empreinte refusée : tenu
- Dépréciation sans empreinte refusée : tenu
- Empreinte acceptée conservée : tenu
- Aucune validation IPCH : tenu

Pièges traités : contester ou déprécier une fiche validée sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
