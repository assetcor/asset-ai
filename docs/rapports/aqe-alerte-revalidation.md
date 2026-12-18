# Rapport — alerte ouverte dans l'enveloppe AQE

Étape : reprendre l'avertissement d'alerte de revalidation ouverte dans l'enveloppe AQE

Résumé : lorsqu'une fiche liée à une méthode AQE a une alerte de revalidation ouverte tout en restant validée, l'enveloppe de calcul reprend l'avertissement « alerte de revalidation ouverte ». Sans alerte ouverte, l'enveloppe ne change pas sur ce point. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée dans le pilote réel. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/aqe/knowledge_bind.py`, `tests/test_aqe_knowledge.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une fiche validée avec alerte ouverte transmet l'avertissement à l'enveloppe ; une fiche validée sans alerte ne l'ajoute pas. Suite entière : 827 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Avertissement repris dans l'enveloppe AQE : tenu
- Absence d'alerte sans effet : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : une expiration ou une mise à jour de source ouvrait la file sans alerter l'exécution AQE tant que le statut restait validé

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune