# Rapport — révision d'énergie, hors taux

Étape : citer la cause de la révision, pas les chiffres

Résumé : la page déposée du 18 novembre 2026 dit que l'Allemagne a révisé les données de « Natural gas through networks » pour septembre 2026. Seule cette phrase est citée. Les taux 18,9 / 19,0 et les contributions 1,71 / 1,72 ne sont pas copiés. Octobre 2026 n'est pas dans le passage. La phrase est le contexte de la méthode. La méthode reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revision_energie_septembre_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_energy_revision_sentence_excludes_rates_and_october`, 1 passé

Critères d'acceptation :

- Phrase présente dans la page déposée : tenu
- Aucun taux ni octobre dans le passage : tenu
- Méthode restée candidate : tenu

Pièges traités : recopier 18,9 / 19,0 ou 1,71 / 1,72 ; faire entrer octobre

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée ; règles `no_causality` et `no_recommendation` sans passage externe

Questions : aucune

Décisions à documenter (ADR) : aucune
