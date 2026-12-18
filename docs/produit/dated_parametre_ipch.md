# Fiche datée IPCH (`dated_parametre_ipch.json`)

**Fichier** : `docs/produit/dated_parametre_ipch.json`  
**Schéma** : `contracts/dated_parametre_ipch.v1.json`  
**Clé** : `ck.inflation.ea_energy_aat_neig_services_2025_2026` (fixe)

## Règles

- Tant que `expires_on` est **null**, la fiche n’est **pas** importable (parcours **K** skip, phase E-15 `dated_fiche`).
- Si `expires_on` est une date `YYYY-MM-DD`, **`source`** et **`recorded_at`** deviennent obligatoires (non vides).
- `expires_on` = date **lue sur la source primaire** (communiqué Eurostat, etc.) — **jamais inventée par l’agent**.
- `recorded_at` = horodatage UTC ISO de la **saisie humaine**.
- `source` = référence textuelle (document, série, passage cité).

**État courant** : fichier produit renseigné (2026-12-10) ; phase E-15 `review_decision` — voir checklist revues.

## Forme attendue (exemple de structure — valeurs à renseigner par humain)

```json
{
  "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
  "expires_on": "YYYY-MM-DD",
  "source": "… référence primaire …",
  "recorded_at": "YYYY-MM-DDTHH:MM:SS+00:00"
}
```

Valeurs convenues avant écriture : `dated_parametre_ipch.en_attente.md`.

## Vérifications après saisie

```bash
export PYTHONPATH=src
python3 scripts/pilot_dated_parametre_status.py
python3 scripts/pilot_e15_dated_parcours_guard.py    # parcours_ready true
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_e15_post_dated_verify.sh
```

Puis rebuild pilote, écran déposé, `SCREEN_DIGESTS` si empreintes changent — voir `corpus-manquant.md` et `pilot-e15-checklist-humain.md`.