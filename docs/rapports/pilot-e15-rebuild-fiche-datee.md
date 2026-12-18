# Rapport — rebuild pilote avec fiche datée importée

Étape : **E-15** — post-saisie `dated_parametre_ipch.json` + correctif file de revue

Résumé : La fiche datée est importée en **candidate** avec KC-06 sans entrer dans l’écran à six fiches ni dans `queue_ready_reviews`. `post_dated_verify.sh` et la suite pytest passent en phase **review_decision**. Il reste **six** append journal humains avant gate code 0.

Fichiers créés ou modifiés :

- `src/asset_ia/product/hicp_pilot.py` — exclusion datée de la file pilote, digests écran
- `src/asset_ia/akb/knowledge/review.py` — `exclude_canonical_keys` sur HTML revue
- `src/asset_ia/product/pilot_preflight.py` — invariant `pristine_deposited` post-datée
- `tests/conftest.py`, e2e/unit pilote — isolation produit / états pre vs post datée
- `docs/produit/dated_parametre_ipch.json` — `expires_on` 2026-12-17 (écriture humaine session précédente)

Tests ajoutés / adaptés : parcours **K**, post-datée e2e, bundle, `review_step`, `review_six` ; suite : **969 passed, 5 skipped** (déc. 2026).

Critères d'acceptation :

| Critère | Statut |
|--------|--------|
| Rebuild corpus avec `import_ready` true sans erreur « écran déjà statué » | OK |
| Datée **candidate**, hors `in_review` et hors HTML écran six fiches | OK |
| `verify_deposited_screen` / `SCREEN_DIGESTS` inchangés (écran déposé non régénéré) | OK |
| `post_dated_verify.sh` → phase `review_decision` | OK |
| `prepare_decision --verify-journal` pour 1ʳᵉ fiche | OK (`journal_dry_run_ok`) |
| Six lignes journal sur corpus | **Humain** |
| `pilot_e15_gate.py --require-human-clear` code 0 | **En attente** |

Pièges traités : pas d’`expires_on` inventé ; pas de `valider` CLI ; datée absente de l’écran déposé vérifié.

Écarts avec la spécification : écran HTML déposé et `SCREEN_DIGESTS` non mis à jour — volontaire tant que les huit empreintes écran ne changent pas (datée hors écran).

Points à vérifier restants :

1. Répéter prepare + dry-run + append pour les 6 `item_id` (`pilot_e15_next_action.py`).
2. Gate et `human_blockers_remaining` false.
3. Mise à jour écran déposé seulement si une regénération change les empreintes des six fiches.

Questions : aucune bloquante côté agent.

Décisions à documenter (ADR) : aucune nouvelle ; E-15 reste `decision_humaine` dans `ecarts.json`.