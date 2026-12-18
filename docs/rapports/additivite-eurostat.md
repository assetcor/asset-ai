# Rapport — additivité lue chez Eurostat

Étape : citer la définition publiée, pas un taux

Résumé : la page déposée du 18 novembre 2026 dit, sous « Methods and definitions », qu'une contribution montre la part d'un composant dans le taux annuel et que le calcul assure l'additivité, au prix d'un arrondi. Cette phrase est le contexte de la méthode. Elle ne contient pas de taux. La méthode reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/additivite_eurostat_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_additivity_sentence_is_method_context_without_a_rate`, 1 passé

Critères d'acceptation :

- Phrase présente dans la page déposée : tenu
- Aucun taux dans le passage : tenu
- Méthode restée candidate : tenu

Pièges traités : recopier un taux d'octobre 2026 ; inventer une tolérance

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
