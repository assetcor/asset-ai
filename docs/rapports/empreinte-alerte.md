# Rapport — empreinte sur alerte

Étape : faire citer l'empreinte courante avant une rétractation ou une contradiction

Résumé : une alerte de rétractation, ou une contradiction, qui touche une fiche doit citer l'empreinte courante de chaque fiche touchée. Sans empreinte, le statut ne change pas. Avec une empreinte périmée, le statut ne change pas. Avec les empreintes courantes, la rétractation renvoie la fiche en revue, et la contradiction la conteste. Le message d'alerte peut porter ces empreintes. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/interface.py`, `contracts/knowledge_revalidation_alert.v1.json`, `tests/test_knowledge_revalidation.py`, `tests/test_knowledge_alerts.py`, `tests/e2e/test_parcours_f.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une rétractation sans empreinte est refusée et laisse la fiche validée ; une empreinte périmée est refusée ; l'empreinte courante renvoie la fiche en revue. Une contradiction sans empreinte est refusée ; une empreinte périmée est refusée ; l'empreinte courante conteste la fiche. Les parcours existants passent ces empreintes. Suite entière : 820 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte obligatoire avant mutation : tenu
- Empreinte périmée refusée sans mutation : tenu
- Empreinte courante autorise la mutation : tenu
- Message d'alerte peut porter les empreintes : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une alerte pouvait changer le statut d'une fiche sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée ; la mise à jour de source sans empreinte

Questions : aucune

Décisions à documenter (ADR) : aucune
