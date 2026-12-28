# Vague 1 / KC-06 — lecture opérateur (hors E-15)

Routine combinée E-15 + vague 1 : **`pilot-operateur-quotidien.md`**.

**Périmètre** : revue métier des fiches candidate et `under_review` ; **aucune** `validated` par l’agent. Outillage **E-15** levé (journal 6/6, phase **clear**) — publication KC via **`vague1-publication-operateur.md`**, distincte du journal pilote.

## Entrée

```bash
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_vague1_publication_preflight.sh   # avant campagne validated KC (post-E-15)
bash scripts/pilot_vague1_readonly_suite.sh       # smoke + dashboard (quotidien)
bash scripts/pilot_vague1_smoke.sh                # smoke seul
bash scripts/pilot_vague1_six_dry_run.sh --prefix 2026121514   # dry-run six fiches (voir vague1-dry-run-scripts.md)
python3 scripts/pilot_vague1_operator_snapshot.py # un JSON : priorités + hints + human_attention
python3 scripts/pilot_operator_dashboard.py       # E-15 + vague 1 (hub combiné)
python3 scripts/pilot_vague1_priorities.py          # file à six + notes SD + règles thème
python3 scripts/pilot_vague1_next_action.py         # prochaine fiche revue + guide lié
python3 scripts/pilot_vague1_dated_expiry_hint.py   # severity expires_on fiche datée
python3 scripts/pilot_vague1_sd_decision_hint.py    # ADR-0024 transcription SD
python3 scripts/pilot_kc06_coverage.py
python3 scripts/pilot_hicp_reverify_deposited_sd.py   # transcrit vs téléchargé (SD)
python3 scripts/pilot_review_index.py
```

`kc06_ready` **true** = seuil de sources atteint pour la fiche (cf. écran : « KC-06 : atteint »). Ce n’est **pas** une validation humaine.

## Écarts transcrit / téléchargé (SD déposé)

Relecture `pilot_hicp_reverify_deposited_sd.py` (déc. 2026) :

| Période | Composante | Champ | Transcrit | Téléchargé |
|---------|------------|-------|-----------|------------|
| 2026-09 | energy | taux annuel % | 18.9 | 19.0 |
| 2026-09 | energy | contribution pp | 1.71 | 1.72 |

`differential_matches_pinned_controle` : **true** — le **rejeu Ribe** du fichier épinglé `sd/controle_differentiel_2026-11-25.json` est inchangé (ses `flagged` portent sur **2025-01** / **2025-06**, pas sur sept. 2026).

Les **`transcription_gaps`** ci-dessus sont un **autre contrôle** : fichier partiel transcrit vs CSV Eurostat téléchargé. Ils sont **connus et stables** (rapport `docs/rapports/pilot-hicp-reverify-deposited-sd.md`). Fiche concernée en priorité : **`ck.inflation.contribution_to_hicp`** (contrôle différentiel + séries SD).

**Décision humaine** (sans correction agent) :

- **Accepter** pour la revue pilote si tu juges l’écart compatible arrondi / transcription manuelle (la méthode n’accepte qu’un écart d’**arrondi** sur le différentiel Ribe, pas une improvisation).
- **Corriger** le dépôt SD (transcription partielle) puis relancer `pilot_hicp_reverify_deposited_sd.py` jusqu’à `transcription_gaps` vide — nouvelle empreinte → nouvelle version candidate, pas écrasement silencieux.

**Échéance produit** : `expires_on` dans `dated_parametre_ipch.json` — feuille **`vague1-dated-expiry-operateur.md`** et CLI `pilot_vague1_dated_expiry_hint.py` (`severity`, checklist).

## Fiches vague 1 (rappel)

| Rôle | Clé |
|------|-----|
| Définition | `ck.inflation.hicp_euro_area` |
| Méthode | `ck.inflation.contribution_to_hicp` |
| Paramètre daté | `ck.inflation.ea_energy_aat_neig_services_2025_2026` |
| Six en revue | biens hors énergie, classification, contribution, cutoff sept. 2026, zone euro, libellé NEIG |

Détail énoncés : `vague1-candidates.md`.

Index des six revues : `vague1-revue-index.md`. Détail **méthode contributions** : `vague1-revue-contribution.md`.

## Ordre de travail suggéré

1. Lire couverture KC-06 (`pilot_kc06_coverage.py`) et l’écran déposé.
2. Trancher les écarts SD signalés par `pilot_hicp_reverify_deposited_sd.py` (arrondi vs erreur).
3. Pour chaque fiche en revue : checklist S5.2 (`pilot-checklist-s52-fr.md`) + décision **hors** CLI `valider` (workflow `pilot-revue-workflow.md`).
4. **Déc. 2026** : E-15 **levé** ; KC six fiches **`validated`** (journal corpus ADR-0025) ; **option A** : `publishable` pilote reste **false** jusqu’au cycle **19/01/2027**.

## Références

- `vague1-revue-index.md` — index complet (six + datée + thème)
- `pilot-e15-levée-express.md` (gate outillage, distinct de la validation vague 1)
- `docs/rapports/kc06-fiche-datee.md`
- `theme.json`, `dated_parametre_ipch.json`