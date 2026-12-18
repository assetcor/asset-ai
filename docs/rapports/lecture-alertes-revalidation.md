# Rapport — alertes ouvertes en lecture JSON

Étape : exposer les alertes de revalidation ouvertes dans la fiche lue en JSON

Résumé : la lecture d'une fiche liste les alertes ouvertes de revalidation, avec l'identifiant de file, le déclencheur et l'empreinte enregistrée. Sans alerte ouverte, le champ est absent et l'avertissement à la lecture est absent. Le schéma de vue de fiche accepte ce champ optionnel. L'écran et la citation réutilisent la même liste. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/akb/knowledge/review.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une alerte ouverte apparaît dans la fiche lue et valide le schéma ; une fiche sans alerte n'a pas le champ. Suite entière : 828 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Champ structuré avec déclencheur et empreinte : tenu
- Absence du champ sans alerte : tenu
- Schéma de vue respecté : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : les alertes ouvertes n'étaient visibles qu'en HTML, pas dans la vue JSON validée par schéma

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune