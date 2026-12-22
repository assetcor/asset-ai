# Pilote IPCH — prochaines actions humaines (déc. 2026)

Lecture seule. L’agent **ne** tranche **pas** SD, **n’append** pas le journal, **ne** saisit **pas** `expires_on` sans ordre explicite.  
Session outillage agent close : **`pilot-fin-session-agent.md`**.

Vérification : `bash scripts/pilot_prochaines_actions.sh` (dashboard + lien doc) ou `bash scripts/pilot_ipch_readonly_suite.sh`.

| Priorité | Sujet | État typique (17/12 après cycle) | Action | Doc / CLI |
|----------|--------|----------------------------------|--------|-----------|
| 1 | **Publication Eurostat 17/12** | Corpus à jour (communiqué, CSV, MANIFEST) | **Terminé** | `vague1-revue-dated.md`, `sd/*__2026-12-17.csv` |
| 2 | **`expires_on` datée** | `2027-01-19` (lu sur communiqué 17/12) | Surveillance ; prochaine mise à jour **après** pub. **19/01/2027** | `vague1-dated-expiry-operateur.md`, `pilot_vague1_dated_expiry_hint.py` |
| 3 | **Comparatif millésime** | `diff_count: 0` (janv.–sept. 2026) | **Terminé** ; conserver trace CLI / rapport | `pilot_dated_vintage_compare.py` |
| 4 | **SD sept. 2026** | Option **A** assumée ; 2 gaps stables | Rien sauf ordre **B** (correction PARTIEL) | `adr-0024-procedures.md`, `notes/adr_0024_worksheet.json` |
| 5 | **Revue KC-06 à six** | Journal **6/6**, file vide | **Terminé** (déc. 2026) ; pas de nouvel append sauf nouvelle version paquet | `notes/pilot_review_journal.jsonl` |
| 6 | **Gate E-15 outillage** | Phase **clear**, post-datée OK | **Terminé** (`ecarts.json` E-15 `code_aligne`) | `pilot-e15-apres-saisie-datee.md` |
| 7 | **Publication KC (six fiches)** | Preflight **OK** ; worksheets **6/6** 7/7 ; statut rebuild **`candidate`** ; journal KC **absent** → `kc_validated_count` **0** | Relecture écran 17/12 puis **`pilot_kc_validation_step.sh --write`** fiche par fiche (ADR-0025) | **`vague1-publication-operateur.md`**, `pilot_kc_validation_step.sh` |
| 8 | **Dépôt git `asset-ai`** | **`main`** poussé sur GitHub (22/12/2026, ADR-0025 + outillage) | **Terminé** pour le lot déc. | remote `origin` → `assetcor/asset-ai` |

## Ordre recommandé (cycle daté 17/12 — fait)

1. ~~Dépôt 17/12~~ sur le corpus.  
2. ~~Compare~~ CSV (`pilot_dated_vintage_compare.py`).  
3. ~~`expires_on` + `source` + `recorded_at`~~ dans `dated_parametre_ipch.json`.  
4. ~~`bash scripts/pilot_e15_post_dated_verify.sh`~~ — phase **clear**.  
5. ~~Rebuild écran~~ `revue_file_empreintes_stables_2026-12-17.html` + `SCREEN_DIGESTS` + MANIFEST.

## Prochain cycle (indicatif, janv. 2027)

1. Dépôt communiqué / CSV du millésime après publication complète (**2027-01-19** annoncée).  
2. `pilot_dated_vintage_compare.py` avec les nouveaux CSV.  
3. Relire *Next release* sur le communiqué ; mettre à jour `dated_parametre_ipch.json` si ordonné.  
4. `pilot_e15_post_dated_verify.sh` ; rebuild / `SCREEN_DIGESTS` seulement si empreintes changent.

## Campagne validation KC (en cours — 22/12/2026)

Ordre suggéré : fiches **1, 2, 4, 6** (règles) ; **5** `hicp_euro_area` **avant** **3** `contribution_to_hicp` (dépendance KC).

Par fiche (après relecture + worksheet 7/7 recoupée à l’écran) :

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_kc_validation_step.sh --item-id <clé> --task-id task-YYYYMMDDhhmm
bash scripts/pilot_kc_validation_step.sh --item-id <clé> --task-id task-YYYYMMDDhhmm --write
bash scripts/pilot_ipch_readonly_suite.sh
```

Première fiche : `ck.inflation.biens_hors_energie_label` (`vague1-revue-regles.md` #1).

## Rappel

- Fiche datée : **hors** journal E-15 à six ; validation KC via journal séparé `notes/pilot_kc_validation_journal.jsonl` pour les six.
- Pytest : **1076** tests collectés (22/12) ; `ecarts.json` encore **1049/16** quick (21/12) — relancer `pilot_pytest_quick.sh` après changement de tests.

Index : `pilot-produit-index.md`.