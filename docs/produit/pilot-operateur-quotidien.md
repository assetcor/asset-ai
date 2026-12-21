# Pilote IPCH — routine opérateur (lecture seule)

**Prérequis** : `export PYTHONPATH=src` ; `export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus`.

## Quotidien (~2–3 min)

```bash
bash scripts/pilot_ipch_readonly_suite.sh
```

Affiche : parcours datée, phase E-15, gate technique, `dashboard_attention`, alignement tête de file, prochaine fiche vague 1.

## Hebdomadaire / avant merge

```bash
bash scripts/pilot_e15_verify_outillage.sh
```

## Avant campagne `validated` KC (post-E-15)

```bash
bash scripts/pilot_release_check.sh
python3 scripts/pilot_vague1_corpus_checklists_status.py --markdown
```

Guide : `vague1-publication-operateur.md` ; brief complet (~1 min) : `pilot_vague1_publication_relector_brief.py`.

## Avant tag / release

```bash
bash scripts/pilot_pytest_quick.sh    # ~1049/16 (mesure 21/12/2026) ; sans six dry-run e2e
bash scripts/pilot_pytest_full.sh     # ~1041/16 (~25–40 min)
```

Logs : `.pytest-quick-last.log`, `.pytest-full-last.log` (ne pas enchaîner `| tail` seul). e2e : `pilot-pytest-e2e-lents.md`. Collecte : **1068** tests (`pytest --collect-only -q`, 21/12/2026). **Une** suite pytest à la fois sur le corpus (quick + e2e en parallèle ≈ progression bloquée ~6 %).

Tableau détaillé : **`pilot-prochaines-actions-humaines.md`**.

## Décisions ouvertes (déc. 2026)

| Sujet | Action |
|-------|--------|
| **ADR-0024** SD | hint + worksheet ; après choix **A/B** : `adr-0024-procedures.md` |
| **expires_on** | `pilot_vague1_dated_expiry_hint.py` (alerte ≤ 3 j UTC) |
| **E-15 gate** | six append journal (`pilot-e15-levée-express.md`) — optionnel si vague 1 seule |
| **Revue KC-06** | dry-run `vague1-dry-run-scripts.md` puis checklists signées |

Hubs : `pilot-produit-index.md`, `pilot-ipch-operateur-e15.md`, `vague1-kc06-operateur.md`, `vague1-e15-files-paralleles.md`.