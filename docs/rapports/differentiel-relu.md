# Rapport — relecture du contrôle différentiel

Étape : relire le fichier épinglé avant toute validation

Résumé : la méthode porte le chemin et l'empreinte de `sd/controle_differentiel_2026-11-25.json`. Cette empreinte est relue sur le fichier. Elle est la même. Un fichier modifié, un chemin qui sort du corpus, ou un corpus absent bloque la validation. La fiche reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/aqe/golden.py`, `tests/test_hicp_import.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/differentiel_relu_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_a_changed_differential_file_blocks_validation`, 1 passé

Critères d'acceptation :

- Empreinte relue identique : tenu
- Fichier modifié refusé : tenu
- Fiche restée candidate : tenu

Pièges traités : valider la méthode sans relire le contrôle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
