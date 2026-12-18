# Rapport — validité sur l'écran de revue

Étape : montrer l'expiration, la dernière vérification et le cas déclaré, sans le résultat

Résumé : aucune fiche de la file n'a de date d'expiration. Aucune n'a de dernière vérification. La méthode déclare le chemin de son cas de référence. Le résultat du cas n'est pas affiché. Les documents portent leur palier. Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_validite_2026-11-25.html`, `notes/revue_file_validite_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : expiration absente, palier et chemin du cas. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` : 14 passés.

Critères d'acceptation :

- Expiration absente, pas inventée : tenu
- Chemin du cas visible, résultat absent : tenu
- 56 cases décochées : tenu

Pièges traités : inventer `expires_on` ; recopier le résultat du cas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
