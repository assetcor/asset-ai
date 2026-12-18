# Rapport — titres dans le paquet

Étape : faire entrer les titres français et anglais dans l'empreinte affichée

Résumé : le titre français et le titre anglais entrent dans l'empreinte du paquet. Le titre français reste en tête de fiche. Le titre anglais est affiché à part. Changer l'un ou l'autre change l'empreinte. Une décision qui cite l'empreinte d'avant ce changement est refusée. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_titres_paquet_2026-11-25.json`.

Tests ajoutés : un autre titre français, puis un autre titre anglais, produisent d'autres empreintes et apparaissent à l'écran. L'empreinte précédente est périmée. Suite entière : 660 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Titres français et anglais dans l'empreinte et à l'écran : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : changer le titre affiché sans que l'empreinte citée change

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
