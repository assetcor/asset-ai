# Rapport — relations du pilote

Étape : relier les fiches sans valider et sans brancher une règle sur le calcul

Résumé : la méthode utilise la définition. Les six règles opérationnelles soutiennent la définition. Aucune règle n'est une dépendance du calcul. Brancher la coupure par `depends_on` fait échouer le cas de référence. Sept relations. Le calcul reste marqué non validé. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_relations_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_an_unvalidated_rule_cannot_be_wired_into_the_calculation`, 1 passé. Série du fichier : 9 passés.

Critères d'acceptation :

- Sept relations, `uses` et `supports` : tenu
- Une dépendance vers une règle non validée bloque le calcul : tenu
- Aucune validation : tenu

Pièges traités : faire d'une règle en revue un paramètre du calcul

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
