# Rapport — KC-06 critique pour la fiche datée

Étape : exiger une source primaire datée (niveau critique) quand la fiche parametre_date est importée

Résumé : avec `expires_on` humain et corpus déposé (pins actifs), le communiqué Eurostat `euro_indicators_2026-11-18.html` est lié en `definition` sur la fiche datée (`link_dated_primary_release`). Le rebuild refuse une fiche datée sans KC-06 prêt. Les séries taux/contributions restent des preuves complémentaires. Tant que `expires_on` est null, rien ne change. Les huit empreintes déposées restent. Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `docs/produit/corpus-manquant.md`, `tests/test_dated_parametre.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le lien primaire rend la fiche KC-06 prête. Suite entière : 857 passés. Validées : aucune.

Critères d'acceptation :

- Document palier 1 daté requis en mode import : tenu
- Échec explicite si KC-06 manquant avec pins : tenu
- Comportement inchangé sans expires_on : tenu
- Aucune validation pilote : tenu

Pièges traités : les jeux de données seuls ne satisfont pas le niveau critique

Écarts avec la spécification : aucun

Points à vérifier restants : remplir `dated_parametre_ipch.json` ; mettre à jour l'écran ; décisions de revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune