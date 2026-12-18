# ADR-0021 — Parcours H pilote IPCH (surveillance)

## Statut
Décidé le 7 décembre 2026.

## Contexte
Le guide partie 4 liste les parcours e2e A–F. Le pilote IPCH (ADR-0020) exige un contrôle récurrent : rebuild candidate, battement surveillance knowledge, huit empreintes de paquet alignées sur l'écran déposé, sans valider de fiche ni inventer `expires_on`.

## Décision
- Ajouter **`parcours-H`** dans la matrice 7.1, fichier `tests/e2e/test_parcours_hicp_surveillance.py`.
- Déclencher via **`orchestrator.task.create`** avec `pilot_task: hicp_surveillance` et `corpus_root` (variable `ASSET_IA_CORPUS_ROOT`, hors dépôt par défaut).
- Le test **s'ignore** si l'écran déposé est absent ; il n'est pas un substitut à la revue humaine des six fiches en revue.
- Parcours H **complète** A–F pour le produit V1 pilote ; pas de renommage des parcours existants du guide.

## Conséquences
- Aucune validation automatique de fiches IPCH.
- Les empreintes attendues restent `SCREEN_DIGESTS` ; toute dérive bloque le rebuild et le parcours.
- La fiche datée `ck.inflation.ea_energy_aat_neig_services_2025_2026` reste bloquée tant que l'humain ne fournit pas `expires_on`.