# Rapport — pages datées en soutien

Étape : relier le document Eurostat déjà déposé aux règles qui n'avaient qu'un contexte

Résumé : chaque page épinglée est de palier 1 et porte sa date de publication. Elle est liée en soutien, une fois par fiche. Le passage cité reste un contexte. Huit documents datés sont liés. Les quatre règles opérationnelles atteignent le niveau critique. La définition et la méthode restent au-dessus de leur seuil. Les deux règles de thème restent sans preuve. Aucune fiche n'est validée. Le texte des communiqués n'est pas stocké.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_dates_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_a_dated_eurostat_page_supports_a_rule_without_validating_it`, 1 passé. Série du fichier : 8 passés.

Critères d'acceptation :

- Règle de coupure avec contexte et soutien, encore candidate : tenu
- Huit pages datées sur le corpus : tenu
- Règles de thème sans preuve : tenu

Pièges traités : remplacer le contexte ; stocker le texte ; valider la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; une revue humaine avant toute validation

Questions : aucune

Décisions à documenter (ADR) : aucune
