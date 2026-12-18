# E-15 — livraison outillage (agent)

**Phase agent : clôture outillage** (déc. 2026) — datée + parcours **K** OK ; **six** append journal humains + gate restent seuls livrables E-15 (`pilot-e15-levée-express.md`). Rapports : `pilot-e15-rebuild-fiche-datee.md`, `pilot-e15-fin-etape-outillage.md`, `pilote-ipch-cloture-outillage.md`.

Lecture seule. **Aucune date ni décision inventée.**

## Ce qui est livré

- CLI / scripts : index `pilot-e15-cli-index.md`
- Contrats JSON : ADR-0023 (`pilot_e15_*`, bundle checks, gate_blocker, playbook, dated guard, blocker_summary)
- Parcours e2e pilote **H–Z** + suppléments E-15 (`pilot-revue-workflow.md`)
- Suite : **974 passed, 5 skipped** avec `expires_on` produit renseigné (rapport `docs/rapports/pilot-e15-suite-971.md`, addendum 2026-12-11)
- Vérification rapide : `bash scripts/pilot_e15_verify_outillage.sh`

## Blocage publication (inchangé)

Ordre convenu :

1. `python3 scripts/pilot_hicp_reverify_deposited_sd.py` (corpus) — **OK** côté agent déc. 2026
2. Écriture `dated_parametre_ipch.json` — **fait** (voir fichier produit)
3. `bash scripts/pilot_e15_post_dated_verify.sh` — **OK** (phase `review_decision`) → **six** append journal (ex. `pilot_e15_review_six.sh`) → `human_closure_check.sh` code 0

| Action | Acteur |
|--------|--------|
| `expires_on` + source + `recorded_at` dans `dated_parametre_ipch.json` | Humain |
| Rebuild, écran déposé, `SCREEN_DIGESTS` | Humain |
| Six décisions journal (`rejeter` / `complements`, pas `valider` CLI) | Humain |

Après datée : `pilot_e15_post_dated_verify.sh` → playbook `pilot-e15-apres-saisie-datee.md` ; clôture journal : `pilot-e15-levée-express.md`.

## Ce que l’agent ne fera pas

- Renseigner `expires_on` ou valider des fiches
- Écrire le journal revue sur le corpus déposé
- Viser `publishable` true sans journal cohérent

## Checklist

`pilot-e15-checklist-humain.md` — cases à cocher pour la levée.

## Références

- Écart **E-15** : `docs/specs/ecarts.json`
- Statut vague 1 : `pilot-e15-statut-vague1.md`
- Rapports agent : `pilot-e15-rapports-index.md`