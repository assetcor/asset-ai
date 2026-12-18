# Rapport — cas de référence rejoué

Étape : exécuter le cas épinglé de la méthode pendant la reconstruction

Résumé : `f14.hicp.annual_contribution` est recalculé sur son cas déposé. Le résultat doit coïncider avec la valeur attendue du fichier. Un échec bloque le pilote. Le chiffre n'est pas recopié dans l'état. Huit fiches restent candidates. La fiche datée reste bloquée. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_cas_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_pinned_reference_case_is_rerun_and_a_failure_blocks_the_pilot`, 1 passé. Série du fichier : 6 passés.

Critères d'acceptation :

- Cas passé, un seul : tenu
- Échec bloquant : tenu
- Aucune validation : tenu

Pièges traités : recopier le résultat du moteur dans la note

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
