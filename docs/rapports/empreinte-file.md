# Rapport — empreinte sur nouvelle file

Étape : faire citer l'empreinte courante avant d'ouvrir toute nouvelle entrée de file de revalidation

Résumé : une nouvelle entrée de file de revalidation doit citer l'empreinte courante, y compris pour une fiche déjà en revue. Sans empreinte, la file n'est pas ouverte. Avec une empreinte périmée, la file n'est pas ouverte. Avec l'empreinte courante, la file est ouverte et l'empreinte est conservée. Une remise en revue d'une fiche validée cite d'abord l'empreinte d'avant le changement de statut, puis la file porte l'empreinte après ce changement. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_revalidation.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une nouvelle file sur une fiche déjà en revue sans empreinte est refusée ; une empreinte périmée est refusée ; l'empreinte courante ouvre la file et la conserve. Les parcours d'alerte, d'expiration, d'AQE et de révision passent. Suite entière : 825 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte obligatoire avant toute nouvelle entrée de file : tenu
- Empreinte périmée refusée sans ouverture : tenu
- Empreinte courante autorise la file et y est conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : une fiche déjà en revue pouvait recevoir une nouvelle file sans citer le paquet affiché ; une mutation avant la file exige l'empreinte d'après mutation pour l'entrée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
