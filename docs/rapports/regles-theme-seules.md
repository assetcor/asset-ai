# Rapport — règles du thème sans passage externe

Étape : ne pas inventer une preuve pour le registre descriptif

Résumé : `ck.inflation.no_causality` et `ck.inflation.no_recommendation` viennent de `theme.json`. Aucun communiqué Eurostat ne les énonce. Elles restent candidates sans lien de preuve. Un lien inventé est refusé. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_import.py`, `tests/test_hicp_import.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/regles_theme_seules_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_theme_only_rules_stay_candidate_without_invented_evidence`, 1 passé

Critères d'acceptation :

- Deux règles candidates sans preuve : tenu
- Preuve inventée refusée : tenu
- Fiches non validées : tenu

Pièges traités : inventer un document pour le registre descriptif

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
