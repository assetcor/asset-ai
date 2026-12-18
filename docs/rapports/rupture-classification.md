# Rapport — annonce de classification

Étape : citer le communiqué déjà déposé, sans changer la série

Résumé : la page `2-17122025-ap` du 17 décembre 2025 contient la phrase qui annonce, au 4 février 2026, l'ECOICOP version 2, les jeux de hasard et la base 2025=100. Cette phrase est un extrait. Le communiqué entier n'est pas stocké. Il n'a pas de balise auteur. Le type retenu est `statistique` parce que la page dit « Euro indicators ». L'extrait est le contexte de `ck.inflation.classification_break`. La règle reste candidate. La série déposée reste en I15. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`, `docs/produit/corpus-manquant.md`. Hors dépôt : `notes/rupture_classification_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_classification_sentence_is_context_and_the_rule_stays_candidate`, `test_a_release_without_the_sentence_is_refused`, 2 passés

Critères d'acceptation :

- Phrase présente dans la page : tenu
- Série non réécrite : tenu
- Règle restée candidate : tenu

Pièges traités : appliquer 2025=100 ; stocker tout le communiqué

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
