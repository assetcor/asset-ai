# Rapport — calcul pendant la revue

Étape : rejouer le cas de référence alors que la fiche est en revue

Résumé : `f14.hicp.annual_contribution` passe encore. L'enveloppe indique `under_review`, plus les mentions « non validée » et « en revalidation ». Le chiffre n'est pas recopié. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_calcul_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : assertion dans `test_the_pilot_stays_candidate_and_keeps_the_dated_fiche_out`. Série du fichier : 8 passés.

Critères d'acceptation :

- Cas passé pendant la revue : tenu
- Exécution marquée non validée : tenu
- Chiffre absent de l'état : tenu

Pièges traités : présenter le calcul comme une fiche validée ; recopier le résultat

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
