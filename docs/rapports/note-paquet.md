# Rapport — note de revue dans le paquet

Étape : faire entrer la note affichée dans l'empreinte citée

Résumé : la note « Cas de référence rejoué : passé. Exécution marquée non validée. » est enregistrée sur la méthode et entre dans son empreinte. Une décision qui cite l'empreinte d'avant la note est refusée. Les sept autres empreintes sont inchangées. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. L'écran épinglé a été réécrit avec la nouvelle empreinte de la méthode.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_note_paquet_2026-11-25.json`.

Tests ajoutés : la note change l'empreinte ; l'empreinte précédente est refusée ; l'empreinte qui contient la note est acceptée pour un complément. Suite entière : 652 passés. Le corpus réel a été reconstruit : une empreinte changée, les autres identiques, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Note visible et dans l'empreinte : tenu
- Seule l'empreinte de la méthode change : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : citer un paquet qui ignore la note affichée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
