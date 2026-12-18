# Rapport — libellé Eurostat hors énergie

Étape : citer le nom de l'agrégat, pas ses taux

Résumé : la page déposée du 18 novembre 2026 contient le libellé `All-items excluding: energy`, dans la section des agrégats sélectionnés. Seul ce libellé est enregistré. Les taux du tableau, dont octobre 2026, ne sont pas copiés. Il est le contexte de `ck.inflation.non_energy_components_label`, lue dans `theme.json` : la somme des trois contributions n'est pas l'inflation hors énergie d'Eurostat. La règle reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `src/asset_ia/product/hicp_import.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`, `docs/produit/corpus-manquant.md`. Hors dépôt : `notes/libelle_hors_energie_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_eurostat_label_is_stored_without_the_table_rates`, 1 passé

Critères d'acceptation :

- Libellé présent dans la page déposée : tenu
- Aucun chiffre dans le passage : tenu
- Règle restée candidate : tenu

Pièges traités : recopier 2,3 % ou octobre 2026 ; confondre ce libellé avec la somme des trois composantes

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
