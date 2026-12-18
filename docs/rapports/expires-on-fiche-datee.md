# Rapport — expires_on humain pour la fiche datée

Étape : permettre l'import de la fiche parametre_date quand l'humain renseigne `expires_on` dans le dépôt produit

Résumé : `docs/produit/dated_parametre_ipch.json` (schéma `dated_parametre_ipch.v1.json`) porte `expires_on`, `source` et `recorded_at`. Tant que `expires_on` est null, le pilote bloque l'import comme avant. Dès qu'une date et sa source sont enregistrées, `knowledge_payloads` importe la fiche en candidate sans valeur inventée. Le rebuild pilote vérifie l'un ou l'autre mode. L'écran déposé et `SCREEN_DIGESTS` ne changent pas tant que la date reste null. Aucune validation pilote. Aucun taux affiché.

Fichiers créés ou modifiés : `contracts/dated_parametre_ipch.v1.json`, `docs/produit/dated_parametre_ipch.json`, `src/asset_ia/product/dated_parametre.py`, `src/asset_ia/product/hicp_import.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_dated_parametre.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : refus sans source ; import candidate avec décision enregistrée. Suite entière : 855 passés. Validées : aucune.

Critères d'acceptation :

- Pas d'invention de date : tenu
- Blocage inchangé tant que null : tenu
- Import avec décision humaine : tenu
- Aucune validation pilote : tenu

Pièges traités : la date ne pouvait entrer que par modification du code

Écarts avec la spécification : aucun

Points à vérifier restants : remplir `dated_parametre_ipch.json` par l'humain ; mettre à jour l'écran déposé si la fiche entre au registre ; décision sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune