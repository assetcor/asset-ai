# Pilote IPCH — parcours opérateur E-15

Lecture seule tant que l’écart **E-15** n’est pas levé par un humain. Aucun `valider` CLI ; pas de `expires_on` inventé.

## 0. Entrée rapide

Vérification outillage (~1 min, sans suite pytest complète) :

```bash
export PYTHONPATH=src
bash scripts/pilot_e15_verify_outillage.sh   # + smoke si ASSET_IA_CORPUS_ROOT défini
```

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
export PYTHONPATH=src
python3 scripts/pilot_e15_operator_snapshot.py
bash scripts/pilot_ipch_readonly_suite.sh        # quotidien (E-15 smoke + vague 1)
python3 scripts/pilot_operator_dashboard.py
bash scripts/pilot_operator_dashboard.sh
python3 scripts/pilot_e15_gate.py --require-human-clear   # code 4 ; stderr = corpus.gate_blocker du snapshot
```

Smoke (technique OK ; succès même si E-15 ouvert — code gate 4 absorbé) :

```bash
bash scripts/pilot_e15_smoke.sh
python3 scripts/pilot_e15_playbook_phase.py   # phase, playbook_doc, operator_hint
```

Après saisie `expires_on` : `bash scripts/pilot_e15_post_dated_verify.sh` (voir section 4).

Puis contrôle technique complet (section 1) avant toute décision journalisée.

## 1. Contrôle technique (corpus)

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
export PYTHONPATH=src
bash scripts/pilot_hicp_checks.sh
# ou objet unique : python3 scripts/pilot_hicp_checks_bundle.py --combined
```

Six JSON sur stdout : verify → preflight public → `e15_status` → `human_actions` → `e15_progress` → `next_action`. Code 0 = preflight strict ok. Parse validé côté code : `parse_pilot_hicp_checks_stdout` (`pilot_hicp_checks_bundle.py`).

Dépôt encore vierge (journal vide, six en revue) : une fois seulement  
`python3 scripts/verify_hicp_deposited_screen.py --pristine-deposited`  
(hors `checks.sh` après la première ligne journal).

## 2. Signaux de blocage

| Outil | Usage |
|--------|--------|
| `pilot_hicp_checks_bundle.py` | Même rebuild que `checks.sh` ; `--combined` = un objet JSON |
| `pilot_dated_parametre_status.py` | Fiche datée (dépôt produit, sans corpus) |
| `pilot_e15_status.py` | Synthèse E-15 sur corpus |
| `pilot_e15_human_actions.py` | File de tâches (`dated_fiche`, `review_decision`, `journal_stale`) |
| `pilot_e15_gate.py` | Code **4** avec `--require-human-clear` (stderr : `operator_hint` + `gate_blocker`) |
| `pilot_e15_gate.py --json` | Statut E-15 + code **0** si strict ok |
| `pilot_e15_progress.py` | Compteurs (revue, journal, actions) |
| `pilot_e15_next_action.py` | Prochaine tâche suggérée (datée → journal périmé → revue) |
| `pilot_e15_prepare_decision.py` | Message revue pour `next_action` (= `review_decision` seulement) |
| `pilot_e15_operator_snapshot.py` | Fiche datée produit + surfaces corpus + `gate_blocker` (un JSON) |
| `pilot_e15_playbook_phase.py` | Phase playbook (`dated_fiche` / `review_decision` / `journal_stale` / `clear`) + lien doc |

Orchestrateur (`pilot_task: hicp_surveillance`) et `collect(..., pilot_corpus_root=…)` exposent les mêmes blocs dans `coverage` / `pilot_hicp`.

## 3. Actions humaines (ordre recommandé)

Checklist imprimable : `docs/produit/pilot-e15-checklist-humain.md`. Bornes agent : `pilot-e15-livraison-agent.md`.

1. Renseigner `docs/produit/dated_parametre_ipch.json` (source, `recorded_at`, date lue sur primaire).
2. Rebuild, mettre à jour l’écran déposé et `SCREEN_DIGESTS` ; parcours **K** déposé.
3. Pour chaque entrée `review_decision` de `human_actions` :  
   `pilot_e15_prepare_decision.py --verify-journal` (ou `pilot_review_decision.py` avec `--item-id` puis `journal_append --dry-run`) → append (parcours **X**).  
   Tant que `next_action` est `dated_fiche`, `prepare_decision` refuse (code 1).

Après chaque append : `checks.sh` **sans** `--pristine-deposited` ; `in_review` doit diminuer.

## 4. Après saisie `expires_on`

Voir `docs/produit/pilot-e15-apres-saisie-datee.md` (parcours **K**, chaîne prepare → append, gate code 0).

## Références

- `docs/produit/pilot-e15-cli-index.md` — index des scripts E-15 / checks  
- `docs/produit/pilot-revue-workflow.md` — matrice parcours H–Z  
- `docs/produit/corpus-manquant.md` — journal ADR-0022  
- `docs/rapports/pilote-ipch-cloture-outillage.md` — synthèse outillage