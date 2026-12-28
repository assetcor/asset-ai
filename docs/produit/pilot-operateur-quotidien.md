# Pilote IPCH — routine opérateur (lecture seule)

**Prérequis** : `export PYTHONPATH=src` ; `export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus`.

## Quotidien (~2–3 min)

```bash
bash scripts/pilot_ipch_readonly_suite.sh
```

Affiche : parcours datée, phase E-15, gate technique, `dashboard_attention`.

## Option A — jusqu’au cycle **19/01/2027** (~2 min, hebdo suffit)

KC **6/6** validées ; **`publishable` false** inchangé. Pas d’append journal ni levée publication.

```bash
python3 scripts/pilot_vague1_dated_expiry_hint.py
bash scripts/pilot_prochaines_actions.sh   # lien doc priorités
```

Alerte datée : sévérité **alert** / **past_due** sur le hint (≤ 3 j UTC avant échéance).

## Hebdomadaire / avant merge

```bash
bash scripts/pilot_e15_verify_outillage.sh
```

## Contrôle publication KC (campagne **clôturée** 23/12/2026)

```bash
bash scripts/pilot_release_check.sh
python3 scripts/pilot_vague1_publication_relector_brief.py
```

Guide : `pilot-handoff-publication-kc.md` (option A).

## Avant tag / release

```bash
bash scripts/pilot_pytest_quick.sh    # ~1051/18 quick (24/12/2026) ; sans six dry-run e2e
bash scripts/pilot_pytest_full.sh     # ~1041/16 (~25–40 min)
```

Logs : `.pytest-quick-last.log`, `.pytest-full-last.log` (ne pas enchaîner `| tail` seul). e2e : `pilot-pytest-e2e-lents.md`. Collecte : **1068** tests (`pytest --collect-only -q`, 21/12/2026). **Une** suite pytest à la fois sur le corpus (quick + e2e en parallèle ≈ progression bloquée ~6 %).

Tableau détaillé : **`pilot-prochaines-actions-humaines.md`**.

## Décisions ouvertes (déc. 2026 → janv. 2027)

| Sujet | Action |
|-------|--------|
| **Publication pilote** | **Option A** : brouillon jusqu’au **19/01/2027** — `pilot-handoff-publication-kc.md` |
| **ADR-0024** SD | option **A** assumée ; rien sauf ordre **B** |
| **expires_on** | surveillance `pilot_vague1_dated_expiry_hint.py` ; cycle millésime : `pilot-prochaines-actions-humaines.md` § janv. 2027 |
| **KC six fiches** | **terminé** — pas d’append `pilot_kc_validation_journal` sauf nouvelle empreinte paquet |

Hubs : `pilot-produit-index.md`, `pilot-ipch-operateur-e15.md`, `vague1-kc06-operateur.md`, `vague1-e15-files-paralleles.md`.