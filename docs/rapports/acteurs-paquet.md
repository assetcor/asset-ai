# Rapport — proposant et relecteur dans le paquet

Étape : faire entrer le proposant et le relecteur dans l'empreinte affichée

Résumé : le proposant et le relecteur entrent dans l'empreinte du paquet. Changer l'un ou l'autre change l'empreinte. Les huit empreintes du pilote ont changé. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_acteurs_paquet_2026-11-25.json`.

Tests ajoutés : un autre relecteur, puis un autre proposant, produisent d'autres empreintes et apparaissent à l'écran. Suite entière : 656 passés. Le corpus réel a été reconstruit : huit empreintes changées, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Proposant et relecteur dans l'empreinte : tenu
- Huit empreintes mises à jour : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : citer un paquet qui ignore qui a proposé et qui relit

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
