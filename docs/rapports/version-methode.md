# Rapport — version de l'implémentation dans le paquet

Étape : faire entrer la version AQE dans l'empreinte de la méthode

Résumé : la preuve de méthode cite la version 0.1 de `f14.hicp.annual_contribution`. Cette version entre dans l'empreinte du paquet. Changer la version liée change l'empreinte. Les sept autres empreintes sont inchangées. Aucun résultat chiffré n'est affiché. Aucune fiche n'est validée. L'écran épinglé a été réécrit avec la nouvelle empreinte de la méthode.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_version_methode_2026-11-25.json`.

Tests ajoutés : une autre version de méthode produit une autre empreinte ; l'écran du pilote affiche la version 0.1. Séries relues : revue et pilote, 13 passés. Le corpus réel a été reconstruit : une empreinte changée, les autres identiques, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Version 0.1 visible et dans l'empreinte : tenu
- Seule l'empreinte de la méthode change : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : citer une méthode sans la version de son implémentation

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
