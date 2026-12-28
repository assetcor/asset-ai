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
| 7 | **Publication KC (six fiches)** | Journal KC **6/6** (`notes/pilot_kc_validation_journal.jsonl`) ; rebuild **6× `validated`** ; `kc_validated_count` **6** ; `publishable` pilote **false** | **Terminé** (23/12/2026) ; pas de nouvel append KC sauf nouvelle version paquet ; suite = décision **publication externe** / `publishable` (humain, hors agent) | **`vague1-publication-operateur.md`**, sauvegarde corpus `notes/backups/2026-12-24-kc-validation-closure/` |
| 8 | **Dépôt git `asset-ai`** | **`main`** sur GitHub (fix rejeu KC **24/12**) | Pousser après commits locaux post-KC / pytest | remote `origin` → `assetcor/asset-ai` |
| 9 | **Publication pilote (`publishable`)** | **Option A** : brouillon interne jusqu’au cycle **19/01/2027** ; KC 6/6 validées ; `publishable` **false** inchangé | **Rien** sur `publishable` / corpus avant janv. ; surveillance `pilot_vague1_dated_expiry_hint.py` + `pilot_ipch_readonly_suite.sh` | `pilot-handoff-publication-kc.md`, `vague1-dated-expiry-operateur.md` |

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

## Campagne validation KC — **clôturée** (23/12/2026)

Six append `valider` sur `notes/pilot_kc_validation_journal.jsonl` ; vérification :  
`python3 scripts/pilot_vague1_publication_preflight.py | jq '.kc_validated_count, .kc_pending_validation_keys'`.

## Rappel

- Fiche datée : **hors** journal E-15 à six ; validation KC via journal séparé `notes/pilot_kc_validation_journal.jsonl` pour les six.
- Pytest quick : **1051 pass / 18 skip** mesuré **24/12/2026** (`ecarts.json` E-15) ; e2e post-KC alignés sur corpus 6/6 validated.

Index : `pilot-produit-index.md`.