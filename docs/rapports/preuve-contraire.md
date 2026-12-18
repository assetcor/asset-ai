# Rapport — avis divergent devant une preuve contraire

Étape : refuser de valider une fiche qui a une preuve contraire sans avis divergent

Résumé : une preuve de rôle `contredit`, ou une relation `contradicts`, bloque la validation tant qu'un avis divergent n'est pas consigné. La fiche reste en revue. L'écran ne crée une section « Preuves contraires » que lorsqu'une telle preuve existe. Les fiches IPCH n'en ont pas. Le corpus réel a été reconstruit : les empreintes correspondent à l'écran épinglé, aucune fiche n'est validée, la section est absente. L'écran n'a pas été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_workflow.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : preuve contraire et relation de contradiction refusées sans avis ; validation possible une fois l'avis consigné. Séries relues : workflow, pilote, revue : 29 passés.

Critères d'acceptation :

- Refus sans avis divergent : tenu
- Section absente quand il n'y a pas de preuve contraire : tenu
- Empreintes IPCH inchangées, aucune validation : tenu

Pièges traités : valider en ignorant une preuve contraire

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
