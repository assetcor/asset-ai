# Vague 1 — surveillance `expires_on` (fiche datée)

**Clé** : `ck.inflation.ea_energy_aat_neig_services_2025_2026`  
**Fichier produit** : `dated_parametre_ipch.json` (jamais de date inventée).

## Lecture seule

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_vague1_dated_expiry_hint.py
python3 scripts/pilot_vague1_priorities.py   # bloc "dated"
bash scripts/pilot_vague1_smoke.sh           # ALERTE sur stderr si ≤ 3 jours UTC
```

Champ **`severity`** du hint : `ok` | `alert` (≤ 3 j) | `past_due` | `missing`.

## Hors périmètre

- **Pas** dans le journal E-15 à six (`under_review` uniquement).
- **Pas** `validated` ni `rejeter` via ce workflow — décision produit sur le paramètre daté.

## Si `alert` ou `past_due`

1. Relire la **source primaire** citée dans `source` du JSON produit.
2. Si la source publie une nouvelle échéance : mettre à jour `expires_on`, `recorded_at`, et `source` si besoin — **saisie humaine**.
3. Rebuild pilote, `pilot_e15_post_dated_verify.sh`, écran déposé / `SCREEN_DIGESTS` si les empreintes changent (`dated_parametre_ipch.md`, `pilot-e15-checklist-humain.md`).
4. Documenter la décision (note interne ou ADR si changement de règle).

## Références

- `vague1-revue-dated.md`
- `dated_parametre_ipch.md`
- `vague1-kc06-operateur.md`