# Rapport — garde-fous journal et parcours L

Étape : refus `valider` et doublons à l'append ; parcours L statut journal

Résumé : `append_journal_entry` refuse `valider` (pilote sans validated) et une seconde ligne identique (`item_id` + `packet_hash`). Le parcours L vérifie `pilot_review_journal_status.py` contre `journal_summary`. La matrice 7.1 inclut parcours-L. Aucune écriture sur le corpus déposé dans les tests e2e.

Fichiers créés ou modifiés : `src/asset_ia/product/pilot_review_journal.py`, `tests/test_pilot_review_journal.py`, `tests/e2e/test_parcours_l_hicp_journal_status.py`, `contracts/test_matrix_7_1.v1.json`, `tests/test_p71_matrix.py`, `docs/produit/corpus-manquant.md`, `docs/decisions/ADR-0022-journal-revue-pilote-ipch.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : refus valider ; refus doublon ; parcours L. Suite entière : 873 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Append rejeter/complements seulement : tenu
- Doublon refusé : tenu
- CLI statut = summary : tenu
- Empreintes déposées : inchangées

Pièges traités : double journalisation accidentelle ; validation pilote via journal

Écarts avec la spécification : aucun

Points à vérifier restants : six décisions rejeter/complements ; `expires_on`

Questions : aucune

Décisions à documenter (ADR) : amendement ADR-0022 (append valider)