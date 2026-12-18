# Rapport — alertes ouvertes dans la citation

Étape : reprendre les alertes ouvertes de revalidation dans la citation et les signaler à la lecture

Résumé : la citation HTML reprend la file de revalidation ouverte de chaque fiche, avec le déclencheur et l'empreinte enregistrée, comme à l'écran de revue. Sans alerte ouverte, la citation ne change pas sur ce point. La lecture d'une fiche avec alerte ouverte ajoute l'avertissement « alerte de revalidation ouverte ». Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/response/cite.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une alerte ouverte apparaît dans la citation avec son empreinte ; l'avertissement à la lecture est présent ; l'absence d'alerte laisse la citation inchangée sur ce point. Suite entière : 825 passés hors aléas intermittents sur `test_foundations` et un test UI non lié. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Alertes ouvertes visibles dans la citation : tenu
- Avertissement à la lecture : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : le relecteur voyait les alertes à l'écran mais pas dans la citation ni dans les avertissements de lecture

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune