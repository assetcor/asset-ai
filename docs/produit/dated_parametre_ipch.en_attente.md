# Fiche datée — valeurs convenues (historique)

**État** : `docs/produit/dated_parametre_ipch.json` renseigné le **2026-12-17** (`expires_on` **2027-01-19**, source communiqué + CSV du 17/12). Ce document garde la procédure d’écriture pour le **prochain** cycle.

Dernière relecture agent : **OK** (`pilot_hicp_reverify_deposited_sd.py` code 0, comparatif vintage **0 écart** janv.–sept. 2026).

## Relecture préalable (obligatoire avant prochaine écriture)

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
export PYTHONPATH=src
bash scripts/pilot_hicp_checks.sh
python3 scripts/pilot_hicp_reverify_deposited_sd.py   # code 0 attendu
python3 scripts/pilot_dated_vintage_compare.py \
  --new-rates sd/prc_hicp_minr__eurostat__<date>.csv \
  --new-contributions sd/prc_hicp_ctr__eurostat__<date>.csv
```

Communiqués déposés (cycle 17/12) : `documents/eurostat/releases/2-17122026-ap.html`, `documents/eurostat/euro_indicators_2026-12-17.html`.

## Valeurs actuelles en produit (référence)

| Champ | Valeur |
|-------|--------|
| `expires_on` | `2027-01-19` (*Next release* sur communiqué 17/12/2026) |
| `source` | `Eurostat, communiqué du 2026-12-17, CSV prc_hicp_ctr/… + prc_hicp_minr/…, téléchargé le 2026-12-17` |
| `recorded_at` | `2026-12-17T13:44:41+00:00` |

Constantes alignées pour aperçu `--write` : `asset_ia.product.dated_parametre_pending` (ne pas écraser le fichier produit sans ordre).

```bash
python3 scripts/pilot_dated_parametre_pending.py           # aperçu JSON
python3 scripts/pilot_dated_parametre_pending.py --write    # seulement si réécriture voulue
```

Écarts transcription énergie sept. 2026 (18,9 % / 1,71 vs 19,0 % / 1,72) : **documentés** (ADR-0024 option A) ; millésime 17/12 inchangé sur la fenêtre fiche.

Après prochaine écriture du JSON : `bash scripts/pilot_e15_post_dated_verify.sh`.