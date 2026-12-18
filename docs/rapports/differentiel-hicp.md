# Rapport — contrôle différentiel épinglé

Étape : citer le contrôle déjà déposé sur la méthode

Résumé : la méthode `ck.inflation.contribution_to_hicp` porte le chemin et l'empreinte de `sd/controle_differentiel_2026-11-25.json`. L'empreinte relue sur le fichier est la même. La fiche reste candidate. Le type de preuve `jeu_de_donnees` n'est pas branché. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_import.py`, `tests/test_hicp_import.py`, `docs/produit/vague1-candidates.md`

Tests ajoutés : assertion d'empreinte dans `tests/test_hicp_import.py`, 3 passés

Critères d'acceptation :

- Empreinte égale au fichier déposé : tenu
- Fiche restée candidate : tenu
- `jeu_de_donnees` résolu : non

Pièges traités : recopier le contrôle comme une série Source Data

Écarts avec la spécification : KC-05 ne résout pas `jeu_de_donnees` (déjà noté en S5.2)

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
