# Rapport — constantes du rapport IPCH (V-AR-03)

Étape : V-AR-03, tableau du premier rapport seulement

Résumé : les constantes utilisées par le brouillon IPCH sont lues dans le code et écrites dans `docs/produit/constantes-hicp.json`. Les seuils réglementaires du catalogue (part de VT, χ², Bâle) restent non sourcés. `expires_on` de la fiche datée n'est pas dans ce tableau.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_constants.py`, `tests/test_hicp_constants.py`, `docs/produit/constantes-hicp.json`, `docs/specs/registre-v.json`, `docs/specs/registre-v.md`

Tests ajoutés : `tests/test_hicp_constants.py` ; résultats : 1 passé

Critères d'acceptation :

- Chaque constante a une source dans `src/asset_ia/` : tenu
- Aucune constante saisie à la main dans le JSON : tenu, le fichier est produit par `sourced_constants`
- V-AR-03 refermé : non, les seuils réglementaires restent ouverts

Pièges traités : V-AR-03 pour le premier rapport

Écarts avec la spécification : la fiche datée attend toujours `expires_on` (KC-12)

Points à vérifier restants : date d'expiration ; seuils réglementaires du catalogue

Questions : quelle date d'expiration pour la fiche des contributions janvier 2025–septembre 2026 ?

Décisions à documenter (ADR) : aucune
