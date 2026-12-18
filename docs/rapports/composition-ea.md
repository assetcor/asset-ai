# Rapport — composition EA20 / EA21

Étape : citer la phrase de composition, pas un taux

Résumé : la page déposée du 18 novembre 2026 dit, sous « Geographical information », que les mois jusqu'en décembre 2025 sont des séries EA20 et que janvier 2026 et après sont des séries EA21. La page dit aussi que la zone euro inclut la Bulgarie depuis le 1er janvier 2026. Cette phrase de composition est le contexte de la définition. Elle ne contient pas de taux. La série déposée n'est pas réécrite. La définition reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/composition_ea_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_ea20_ea21_sentence_is_context_and_the_definition_stays_candidate`, 1 passé

Critères d'acceptation :

- Phrase présente dans la page déposée : tenu
- Aucun taux dans le passage : tenu
- Définition restée candidate : tenu

Pièges traités : recopier un taux d'octobre 2026 ; citer EA21 sans la phrase qui l'introduit

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
