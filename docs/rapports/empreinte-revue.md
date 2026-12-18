# Rapport — empreinte sur remise en revue

Étape : faire citer l'empreinte courante avant de renvoyer une fiche validée ou contestée en revue

Résumé : une remise en revue d'une fiche validée ou contestée doit citer l'empreinte courante. Sans empreinte, le statut ne change pas. Avec une empreinte périmée, le statut ne change pas. Avec l'empreinte courante, la fiche passe en revue et l'empreinte est conservée dans la file. Les appels AQE, les révisions de dépendance et les messages d'alerte fournissent cette empreinte. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/interface.py`, `src/asset_ia/aqe/golden.py`, `src/asset_ia/aqe/propagate.py`, `tests/test_knowledge_revalidation.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une remise en revue sans empreinte est refusée ; une empreinte périmée est refusée ; un message d'alerte avec l'empreinte courante renvoie la fiche en revue et conserve l'empreinte dans la file. Les parcours AQE et de révision existants passent. Suite entière : 822 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte obligatoire avant changement de statut : tenu
- Empreinte périmée refusée sans mutation : tenu
- Empreinte courante autorise la remise en revue : tenu
- Empreinte conservée dans la file : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une fiche validée pouvait revenir en revue sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
