# Rapport — alias dans le paquet

Étape : faire entrer les alias dans l'empreinte du paquet affiché

Résumé : chaque fiche affiche ses alias, et ces alias entrent dans l'empreinte. Un alias ajouté pendant que la fiche est candidate change l'empreinte. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit avec les nouvelles empreintes.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_alias_paquet_2026-11-25.json`.

Tests ajoutés : un alias supplémentaire produit une autre empreinte et apparaît à l'écran. Suite entière : 651 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Alias visible et dans l'empreinte : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : citer un paquet qui ignore un libellé de recherche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
