# Rapport — relation figée pendant la revue

Étape : refuser une relation qui modifierait une fiche déjà en revue

Résumé : une relation est refusée si l'une des deux fiches est en revue. Le nombre de relations ne change pas. Une demande de compléments ramène la fiche en candidate, où la relation peut être posée. Une dépendance vers une fiche qui a déjà une analyse d'impact reste acceptée : la liste d'impact est mise à jour et la fiche dépendante entre en file. Les relations du pilote sont posées avant l'ouverture de la revue. Les empreintes épinglées sont inchangées. Aucune fiche IPCH n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_workflow.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : relation refusée pendant la revue, acceptée après complément. Suite entière : 648 passés. Le corpus réel a été reconstruit : empreintes identiques, fiches validées aucune, six fiches en revue.

Critères d'acceptation :

- Relation refusée pendant la revue : tenu
- Mise à jour d'une analyse d'impact existante : tenu
- Empreintes du pilote inchangées : tenu
- Aucune validation IPCH : tenu

Pièges traités : modifier le paquet affiché en ajoutant une relation pendant la revue

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
