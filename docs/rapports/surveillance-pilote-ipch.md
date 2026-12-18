# Rapport — battement surveillance pilote IPCH

Étape : exécuter la surveillance knowledge sur l'état reconstruit du pilote sans déplacer les huit empreintes déposées

Résumé : `run_pilot_surveillance` enchaîne `assert_screen_digests_unchanged` (empreintes courantes vs `SCREEN_DIGESTS`), le battement `knowledge_revalidation`, un snapshot validé par contrat, et refuse toute expiration enfilée tant qu'aucune fiche validée n'a d'échéance. Les empreintes de file ouverte sur fiches en revue doivent rester celles de l'écran. La fiche datée sans `expires_on` reste hors scan. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le pilote reconstruit survit au battement avec les huit empreintes inchangées. Suite entière : 843 passés hors aléa intermittent sur `test_foundations`. Le corpus réel reste ALL_SAME sur rebuild. Validées : aucune.

Critères d'acceptation :

- Huit empreintes stables avant et après surveillance : tenu
- Pas d'expiration sur état pilote courant : tenu
- File ouverte alignée sur l'écran quand elle existe : tenu
- Aucune validation pilote : tenu

Pièges traités : la surveillance pouvait être lancée hors pilote sans garde-fou sur les empreintes déposées

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de `ck.inflation.ea_energy_aat_neig_services_2025_2026` ; décision humaine sur les six fiches en revue avec empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune