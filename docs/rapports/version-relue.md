# Rapport — version relue dans le paquet

Étape : faire entrer la version relue dans l'empreinte affichée

Résumé : la version de la fiche entre dans l'empreinte du paquet et s'affiche sur l'écran de revue. Changer cette version change l'empreinte. Une décision qui cite l'empreinte d'avant ce changement est refusée. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_version_relue_2026-11-25.json`.

Tests ajoutés : une version `v2.0` change l'empreinte, s'affiche, et rend l'empreinte précédente périmée. Suite entière : 658 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Version relue dans l'empreinte et à l'écran : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : relire une fiche sans que l'empreinte cite la version affichée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
