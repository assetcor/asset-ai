# Rapport — type de fiche dans le paquet

Étape : faire entrer le type de fiche dans l'empreinte affichée

Résumé : le type de fiche entre dans l'empreinte du paquet et s'affiche sur l'écran de revue. Changer ce type change l'empreinte. Une décision qui cite l'empreinte d'avant ce changement est refusée. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_type_paquet_2026-11-25.json`.

Tests ajoutés : un type `limite` change l'empreinte, s'affiche, et rend l'empreinte précédente périmée. Suite entière : 659 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Type de fiche dans l'empreinte et à l'écran : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : relire une fiche sans que l'empreinte cite le type affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
