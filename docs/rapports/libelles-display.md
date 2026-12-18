# Rapport — deux libellés d'affichage, un libellé Eurostat

Étape : montrer ce que les agrégats d'affichage ne sont pas

Résumé : le libellé `All-items excluding: energy`, déjà lu sur la page du 18 novembre 2026, est le contexte de `ck.inflation.non_energy_components_label` et de `ck.inflation.biens_hors_energie_label`. Les deux règles disent qu'un agrégat d'affichage n'est pas l'inflation hors énergie d'Eurostat. Aucun taux n'est recopié. Les deux fiches restent candidates. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/libelles_display_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : le test du libellé Eurostat couvre les deux règles, 1 passé

Critères d'acceptation :

- Même passage pour les deux règles : tenu
- Aucun taux : tenu
- Fiches restées candidates : tenu

Pièges traités : confondre un agrégat d'affichage avec le libellé Eurostat

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; règles `no_causality` et `no_recommendation` sans passage externe

Questions : aucune

Décisions à documenter (ADR) : aucune
