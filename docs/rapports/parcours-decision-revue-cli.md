# Rapport — parcours J décision revue CLI

Étape : e2e `pilot_review_decision.py`, contrat checklist dans payload, parcours K matrice, fixture valider humaine

Résumé : le parcours J compare la sortie CLI au builder in-process, valide le message catalogue (`accept`), et vérifie que le corpus logique reste inchangé (six fiches toujours en revue). Le parcours refuse une fiche candidate via CLI (code 1). `pilot_review_decision_payload` valide aussi `pilot_review_checklist.v1.json`. La matrice 7.1 enregistre parcours-J et parcours-K (import daté conditionnel). Aucun dispatch ni validation pilote sur corpus déposé.

Fichiers créés ou modifiés : `tests/e2e/test_parcours_j_hicp_review_decision.py`, `tests/e2e/test_parcours_k_hicp_dated_import.py` (renommage matrice), `tests/fixtures/pilot_checklist_valider.json`, `contracts/test_matrix_7_1.v1.json`, `tests/test_p71_matrix.py`, `src/asset_ia/product/hicp_pilot.py`, `.env.example`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : parcours J (deux cas) ; matrice K. Suite entière : 865 passés, 1 ignoré (parcours K si expires_on null). Validées : aucune.

Critères d'acceptation :

- CLI = message in-process : tenu
- Corpus déposé non muté par le script : tenu
- Refus candidate hors under_review : tenu
- Empreintes déposées non touchées : tenu

Pièges traités : confusion script = décision posée

Écarts avec la spécification : aucun

Points à vérifier restants : handle humain sur les six fiches ; `expires_on` pour parcours K

Questions : aucune

Décisions à documenter (ADR) : aucune