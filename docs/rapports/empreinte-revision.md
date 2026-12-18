# Rapport — empreinte sur révision

Étape : faire citer l'empreinte courante avant de réviser une fiche validée ou contestée

Résumé : une révision d'une fiche validée ou contestée doit citer l'empreinte courante. Sans empreinte, la version et le statut ne changent pas. Avec une empreinte périmée, la version et le statut ne changent pas. Avec l'empreinte courante, une nouvelle version est écrite, la fiche passe en revue, et l'empreinte est conservée dans le journal. Les dépendants continuent de citer leur empreinte courante. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_revalidation.py`, `tests/e2e/test_parcours_f.py`, `tests/test_knowledge_workflow.py`, `tests/test_aqe_knowledge.py`, `tests/test_p58_propagate.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une révision sans empreinte est refusée ; une empreinte périmée est refusée ; l'empreinte courante autorise la révision et apparaît dans le journal. Les parcours existants de révision passent. Suite entière : 824 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte obligatoire avant révision d'une fiche validée ou contestée : tenu
- Empreinte périmée refusée sans mutation : tenu
- Empreinte courante autorise la révision : tenu
- Empreinte conservée dans le journal : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une fiche validée pouvait être révisée sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
