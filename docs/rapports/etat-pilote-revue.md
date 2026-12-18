# Rapport — file de revue

Étape : proposer les fiches qui atteignent KC-06, sans les valider

Résumé : six fiches passent de candidate à under_review. Le proposant est l'investigation. Le relecteur désigné est `validation`, et il est distinct. Les deux règles de thème restent candidates, sans preuve. La fiche datée reste bloquée. Aucune décision de revue n'est prise. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_revue_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : aucun nouveau fichier ; les assertions de statut du pilote couvrent la file. Série du fichier : 8 passés.

Critères d'acceptation :

- Six fiches en revue, deux règles de thème candidates : tenu
- Relecteur différent du proposant : tenu
- Aucune validation : tenu

Pièges traités : valider dans le même passage ; mettre une règle de thème en revue

Écarts avec la spécification : la file est en mémoire ; elle disparaît avec le processus

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches en revue

Questions : aucune

Décisions à documenter (ADR) : aucune
