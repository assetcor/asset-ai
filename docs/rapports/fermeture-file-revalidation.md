# Rapport — fermeture de la file après décision humaine

Étape : fermer les alertes de revalidation ouvertes lorsque l'humain valide ou rejette une fiche en revue

Résumé : lorsqu'une décision de revue est « valider » ou « rejeter », toutes les entrées de file ouvertes de la fiche passent au statut fermé. La lecture JSON, l'écran, la citation et l'enveloppe AQE ne montrent plus d'alerte ouverte. Une décision « compléments » laisse la file ouverte : le motif de revalidation reste actif tant que la fiche n'est pas tranchée. Le journal de décision peut porter la liste des identifiants de file fermés. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/vocab.py`, `src/asset_ia/akb/knowledge/metrics.py`, `tests/test_knowledge_revalidation.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : validation ferme les entrées ouvertes et retire les alertes à la lecture ; compléments laisse la file ouverte. Suite entière : 831 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Fermeture sur valider ou rejeter : tenu
- File ouverte conservée sur compléments : tenu
- Lecture sans alerte après validation : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : une fiche revalidée gardait des alertes ouvertes dans la file alors que l'humain avait statué

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune