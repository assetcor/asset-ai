# Rapport — date de version dans le paquet

Étape : faire entrer la date d'écriture de la version dans l'empreinte affichée

Résumé : la date d'écriture entre dans l'empreinte du paquet. L'écran et la citation la montrent à l'heure de Paris. Changer cette date change l'empreinte. Une décision qui cite l'empreinte d'avant ce changement est refusée. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_date_version_2026-11-25.json`.

Tests ajoutés : une autre date d'écriture change l'empreinte, s'affiche à l'heure de Paris, et rend l'empreinte précédente périmée. Suite entière : 675 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Date d'écriture dans l'empreinte, à l'écran et dans la citation, en heure de Paris : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : relire une version sans que l'empreinte cite la date à laquelle elle a été écrite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
