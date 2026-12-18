# Rapport — alertes structurées dans l'enveloppe AQE

Étape : reprendre les alertes ouvertes de revalidation dans `knowledge_ref` de l'enveloppe AQE

Résumé : lorsqu'une fiche liée à une méthode AQE a une alerte de revalidation ouverte, l'enveloppe de calcul inclut dans `knowledge_ref` la même liste structurée que la lecture JSON de fiche : identifiant de file, déclencheur, empreinte enregistrée. L'avertissement texte « alerte de revalidation ouverte » est conservé. Sans alerte ouverte, le champ est absent. Le schéma d'enveloppe accepte ce champ optionnel. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée dans le pilote réel. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/aqe/knowledge_bind.py`, `contracts/result_envelope.v1.json`, `tests/test_aqe_knowledge.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une fiche validée avec alerte ouverte transmet la liste structurée et valide l'enveloppe ; une fiche validée sans alerte n'ajoute pas le champ. Suite entière : 829 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Liste structurée dans `knowledge_ref` : tenu
- Absence du champ sans alerte : tenu
- Schéma d'enveloppe respecté : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : les agents ne pouvaient lire que l'avertissement en français, pas les déclencheurs ni les empreintes en JSON validé

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune