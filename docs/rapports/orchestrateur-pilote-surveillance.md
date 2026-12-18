# Rapport — parcours orchestrateur surveillance pilote IPCH

Étape : reconstruire le pilote, tick surveillance et répondre par `orchestrator.task.status` validé

Résumé : une tâche `orchestrator.task.create` avec `pilot_task: hicp_surveillance` et `corpus_root` reconstruit l'état pilote, envoie `knowledge.surveillance.tick` avec les empreintes du rebuild comme référence, et renvoie `decision: pilot_surveillance` avec snapshot knowledge validé dans `coverage`. Aucune fiche n'est validée ; les avertissements signalent la fiche datée bloquée et le caractère non publiable. L'écran déposé n'a pas été réécrit. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `contracts/orchestrator_task_create.v1.json`, `src/asset_ia/orchestrator.py`, `src/asset_ia/loop.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_orchestrator.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : classification exige `corpus_root` ; le parcours orchestrateur reconstruit, journalise et valide le statut. Suite entière : 849 passés hors aléa intermittent sur `test_foundations`. Le corpus réel reste ALL_SAME sur rebuild. Validées : aucune.

Critères d'acceptation :

- Tâche typée dans le contrat create : tenu
- Rebuild + tick + statut validé : tenu
- Empreintes ancrées sur le rebuild : tenu
- Aucune validation pilote : tenu

Pièges traités : le tick pilote exigeait `SCREEN_DIGESTS` constant même sur fixture sans écran déposé

Écarts avec la spécification : parcours produit déclaré hors tableau Word 6.3 classique (comme parcours C)

Points à vérifier restants : `expires_on` de la fiche datée ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune