# Rapport — relation refusée sur une fiche validée

Étape : refuser une relation dès qu'une fiche n'est plus candidate

Résumé : une relation ne se pose qu'entre deux candidates. Une fiche validée refuse un nouveau lien, et le nombre de relations ne change pas. La corriger passe par une nouvelle version : l'empreinte citée reste celle de la décision, et la fiche signale que le contenu a changé. Une dépendance vers une fiche en revue qui a déjà une analyse d'impact reste acceptée. Une méthode ne peut pas être validée tant qu'une fiche dont elle dépend ne l'est pas. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_workflow.py`, `tests/test_knowledge_revalidation.py`, `tests/test_knowledge_deprecate.py`, `tests/test_aqe_knowledge.py`, `tests/test_p58_propagate.py`, `tests/e2e/test_parcours_f.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : relation refusée après validation ; révision ensuite, empreinte citée conservée et écart de contenu signalé. Les dépendances de test sont posées avant la validation, la cible d'abord. Suite entière : 649 passés.

Critères d'acceptation :

- Relation refusée hors candidate : tenu
- Mise à jour d'une analyse d'impact en revue : tenu
- Méthode non validée si la dépendance ne l'est pas : tenu
- Aucune validation IPCH : tenu

Pièges traités : ajouter un lien à une fiche déjà validée et changer ainsi le paquet cité

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
