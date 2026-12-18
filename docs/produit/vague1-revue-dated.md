# Vague 1 — fiche datée `ck.inflation.ea_energy_aat_neig_services_2025_2026`

**Statut** : `candidate` importée, KC-06 **atteint**, hors file **`under_review` à six**.  
`expires_on` : **2027-01-19** (`dated_parametre_ipch.json`, lu sur communiqué du **2026-12-17**). Millésime courant CSV : **2026-12-17**. Pin KC-06 code : `DATED_PRIMARY_RELEASE` = `releases/2-17122026-ap.html`. Écran : `notes/revue_file_empreintes_stables_2026-12-17.html` (empreintes `SCREEN_DIGESTS` du 17/12). Communiqué six fiches inchangé : `euro_indicators_2026-11-18.html`.

## Ce qui est déjà fait (outillage)

- Import conditionnel parcours **K** après saisie humaine `expires_on`.
- Rebuild pilote : fiche visible en **candidate** datée, pas dans l’écran à six cases.

## Ce qui n’est pas le journal E-15

Les six append `review_decision` du gate E-15 ciblent uniquement les fiches **`under_review`**.  
`pilot_review_decision.py` sur cette clé renvoie : **`fiche hors revue active`** — **normal**.

La revue de ce paramètre daté suit le **workflow KC-06 métier** (sources primaires, millésime, contributions) hors file pilote à six, ou une **future** mise en `under_review` si le produit le décide.

## Contrôles lecture seule

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 scripts/pilot_dated_parametre_status.py
python3 scripts/pilot_vague1_dated_expiry_hint.py
python3 scripts/pilot_kc06_coverage.py   # dated_kc06_ready
python3 scripts/pilot_hicp_reverify_deposited_sd.py
python3 scripts/pilot_dated_vintage_compare.py \
  --new-rates sd/prc_hicp_minr__eurostat__<date>.csv \
  --new-contributions sd/prc_hicp_ctr__eurostat__<date>.csv
```

Comparatif **ancien / nouveau** (janv. 2025 – sept. 2026) entre le millésime 2026-11-25 et de nouveaux CSV déposés ; JSON validé, sans écriture produit.

Surveillance : `python3 scripts/pilot_vague1_priorities.py` — champs `days_until_expires_on`, `expires_on_alert` (≤ 3 jours UTC), `expires_on_past_due`. Le smoke `pilot_vague1_smoke.sh` écrit l’alerte sur **stderr** sans faire échouer la chaîne.

Références : `dated_parametre_ipch.md`, `docs/rapports/kc06-fiche-datee.md`, `pilot-e15-apres-saisie-datee.md`.