# Rapport — preuves séries pour la fiche datée

Étape : lier les jeux de données déposés (taux et contributions) à la fiche parametre_date quand elle est importée

Résumé : si `dated_parametre_ipch.json` porte une date humaine, le rebuild rattache les instantanés `prc_hicp_minr/M/RCH_A/` (contexte) et `prc_hicp_ctr/` (soutient) à `ck.inflation.ea_energy_aat_neig_services_2025_2026`, en plus des liens existants vers la méthode et la définition. La procédure est documentée dans `corpus-manquant.md`. Tant que `expires_on` est null, aucun lien ni registre. Les huit empreintes déposées restent inchangées. Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `docs/produit/corpus-manquant.md`, `tests/test_dated_parametre.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : routage des préfixes séries vers la fiche datée enregistrée. Suite entière : 856 passés. Validées : aucune.

Critères d'acceptation :

- Liens seulement si la fiche est au registre : tenu
- Taux et contributions ciblés : tenu
- Documentation dépôt humain : tenu
- Aucune validation pilote : tenu

Pièges traités : la fiche datée importée n'aurait pas reçu les séries Eurostat déjà restaurées

Écarts avec la spécification : aucun

Points à vérifier restants : remplir `dated_parametre_ipch.json` ; mettre à jour l'écran après import ; décision sur les fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune