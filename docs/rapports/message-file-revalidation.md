# Rapport — file structurée dans la réponse d'alerte

Étape : renvoyer les entrées de file créées dans la réponse au message `knowledge.revalidation.alert`

Résumé : lorsque la surveillance déclenche une alerte de revalidation, la réponse `library.validation.result` peut porter `revalidation_queued` : pour chaque entrée ouverte concernée, la clé de fiche, l'identifiant de file, le déclencheur et l'empreinte enregistrée. Sans mise en file, le champ est absent. Le message `knowledge.get` reprend les alertes ouvertes dans le schéma de fiche, comme la lecture directe. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/interface.py`, `contracts/library_validation_result.v1.json`, `tests/test_knowledge_revalidation.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une alerte d'expiration renvoie `revalidation_queued` validé par schéma ; `knowledge.get` renvoie les alertes ouvertes dans le payload. Suite entière : 832 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Liste structurée dans la réponse d'alerte : tenu
- Absence du champ sans file créée : tenu
- `knowledge.get` aligné sur la vue fiche : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : l'orchestrateur ne voyait qu'un `object_id` isolé, sans détail des files ouvertes ni empreintes pour traiter l'alerte en JSON

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune