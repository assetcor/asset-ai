# Rapport — file de revalidation à l'écran

Étape : rafraîchir l'empreinte d'une alerte ouverte et l'afficher à l'écran de revue

Résumé : une alerte déjà ouverte pour le même déclencheur cite à nouveau l'empreinte courante ; si le paquet a changé, l'empreinte enregistrée est mise à jour. Une empreinte périmée est refusée. L'écran de revue liste les alertes ouvertes de chaque fiche, avec le déclencheur et l'empreinte enregistrée. Sans alerte ouverte, l'écran ne change pas sur ce point. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_revalidation.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une alerte ouverte rafraîchit son empreinte si le paquet change ; une empreinte périmée est refusée au rafraîchissement ; l'écran affiche déclencheur et empreinte ; l'absence d'alerte laisse l'écran inchangé. Suite entière : 826 passés hors aléa environnemental sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte vérifiée sur une alerte déjà ouverte : tenu
- Empreinte enregistrée mise à jour si le paquet change : tenu
- Alertes ouvertes visibles à l'écran avec empreinte : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une alerte ouverte pouvait garder une empreinte périmée sans nouvelle vérification ; le relecteur ne voyait pas les alertes ouvertes

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune