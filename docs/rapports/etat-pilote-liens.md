# Rapport — contextes repris à la reconstruction

Étape : relier les phrases déjà déposées quand le pilote est reconstruit

Résumé : cinq communiqués épinglés par empreinte redeviennent des documents, chacun une seule fois. Neuf liens de contexte sont reposés. Aucun extrait ne contient un taux. Huit fiches restent candidates. La fiche datée reste bloquée. Les deux règles de thème sans passage externe n'en reçoivent pas. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_liens_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_pinned_releases_are_relinked_and_a_bad_hash_is_refused`, 1 passé. Série du fichier : 3 passés.

Critères d'acceptation :

- Neuf liens : tenu
- Empreinte différente refusée : tenu
- Aucune validation : tenu

Pièges traités : recopier un taux ; créer deux documents pour la même page

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
