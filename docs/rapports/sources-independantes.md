# Rapport — source lue sur le lien de preuve

Étape : ne plus compter deux cibles d'une même source comme deux sources

Résumé : le lien enregistre `source_id` lu sur le document, le passage ou l'instantané. Une méthode AQE et un rapport Asset Play n'ont pas cet identifiant. Au niveau fort, la validation exige deux sources distinctes. Deux documents Eurostat ne suffisent pas. Eurostat et la BCE suffisent. Aucune fiche IPCH n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_kc06.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : `test_two_targets_from_one_source_are_not_enough_for_the_strong_level`, 1 passé. Série KC-06 : 4 passés.

Critères d'acceptation :

- Source lue, pas saisie : tenu
- Deux cibles Eurostat refusées au niveau fort : tenu
- Fiches IPCH non validées : tenu

Pièges traités : traiter deux séries Eurostat comme deux auteurs

Écarts avec la spécification : l'indépendance des personnes au sein d'une même institution n'est pas représentée

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
