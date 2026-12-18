# Rapport — couverture des preuves

Étape : mesurer KC-06 sur les fiches candidates, sans les valider

Résumé : après reconstruction, chaque fiche reste candidate. La définition a deux sources, Eurostat et la BCE, et atteint son niveau léger. La méthode a Eurostat en preuve de calcul et atteint son niveau standard. Quatre règles opérationnelles n'ont qu'un contexte, qui ne compte pas pour KC-06. Les deux règles de thème n'ont aucune preuve. Une preuve ajoutée à ces deux règles est refusée. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_couverture_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_a_theme_only_rule_refuses_a_deposited_passage`, 1 passé. Série du fichier : 7 passés.

Critères d'acceptation :

- Deux institutions sur la définition : tenu
- Règles de thème sans preuve : tenu
- Aucune validation : tenu

Pièges traités : compter un contexte comme une source ; inventer une preuve pour une règle de thème

Écarts avec la spécification : les règles de coupure, de rupture et de libellés restent sous le niveau critique, parce que leur preuve est un contexte

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
