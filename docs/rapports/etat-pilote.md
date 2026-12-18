# Rapport — état du pilote IPCH

Étape : reconstruire le registre candidate sans le valider

Résumé : `build_pilot_candidates` importe les règles du thème et les fiches du premier rapport. Huit fiches restent candidates. La fiche datée reste bloquée : `expires_on` absent. Le contrôle différentiel est relu sur le corpus. Aucune fiche n'est validée. Le pilote reste non publiable. Octobre 2026 reste exclu.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_pilot_stays_candidate_and_keeps_the_dated_fiche_out`, `test_a_changed_differential_blocks_the_pilot_status`, 2 passés

Critères d'acceptation :

- Huit candidates : tenu
- Fiche datée hors registre : tenu
- Différentiel relu : tenu
- Aucune validation : tenu

Pièges traités : valider en reconstruisant ; inventer `expires_on`

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
