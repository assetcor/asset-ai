# Rapport — cas déclarés dans le paquet

Étape : faire entrer la liste des cas de référence déclarés dans l'empreinte affichée

Résumé : la liste des cas déclarés entre dans l'empreinte du paquet, y compris quand elle est vide. Un chemin sans empreinte de fichier reste dans cette liste et n'entre pas dans les contrôles. Il s'affiche sur l'écran de revue et dans la citation. Une décision qui cite l'empreinte d'avant ce chemin est refusée. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_cas_declares_2026-11-25.json`.

Tests ajoutés : un cas déclaré sans empreinte de fichier change l'empreinte du paquet, s'affiche à l'écran et dans la citation, n'entre pas dans les contrôles, et rend l'empreinte précédente périmée. Suite entière : 664 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Liste des cas déclarés dans l'empreinte, à l'écran et dans la citation : tenu
- Chemin sans empreinte de fichier conservé : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : afficher un cas déclaré que l'empreinte citée ignore parce que le fichier n'a pas d'empreinte

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
