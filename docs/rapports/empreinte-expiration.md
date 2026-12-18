# Rapport — empreinte sur expiration

Étape : faire citer l'empreinte courante avant d'ouvrir une file d'expiration

Résumé : une alerte d'expiration qui touche une fiche doit citer l'empreinte courante de chaque fiche touchée. Sans empreinte, la file n'est pas ouverte. Avec une empreinte périmée, la file n'est pas ouverte. Avec les empreintes courantes, la file est ouverte et le statut reste inchangé. Le message d'alerte peut porter ces empreintes. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/interface.py`, `tests/test_knowledge_revalidation.py`, `tests/e2e/test_parcours_f.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une expiration sans empreinte est refusée et n'ouvre pas la file ; une empreinte périmée est refusée ; l'empreinte courante ouvre la file sans changer le statut et conserve l'empreinte. Suite entière : 823 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte obligatoire avant ouverture de la file : tenu
- Empreinte périmée refusée sans ouverture : tenu
- Empreinte courante autorise la file sans changer le statut : tenu
- Empreinte conservée dans la file : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une expiration pouvait ouvrir la file sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
