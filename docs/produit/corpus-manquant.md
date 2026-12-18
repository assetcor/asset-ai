# Corpus et fichiers Source Data — S9.2

Thème : ADR-0020 (amendé 22 novembre 2026). **Aucun HTTP.** Dépôt manuel.

## Dossiers locaux (étape 2)

Racine recommandée : `~/Documents/asset-ia-corpus/`

| Sous-dossier | Rôle |
|---|---|
| `documents/eurostat/` | PDF/HTML Library (méthodo, releases) |
| `documents/ecb/` | PDF/HTML Library BCE |
| `documents/contraire/` | Document contraire (écarts) |
| `documents/interne/` | Seulement s’il existe déjà |
| `sd/` | Fichiers Source Data : taux annuels, poids, contributions |

Chaque fichier dans `sd/` doit avoir une fiche d’accompagnement (même nom + `.meta.json` ou ligne dans `sd/MANIFEST.jsonl`) avec au minimum :

- `source` (ex. `eurostat`)
- `retrieved_on` (date UTC `YYYY-MM-DD`)
- `content_hash` (SHA-256 du fichier) — ou laisser le code le calculer **après** dépôt, mais `source` + `retrieved_on` restent obligatoires avant acceptation

Sans `source` / `retrieved_on` : **refus**.

## Fiche datée (`expires_on`)

Fichier produit : `docs/produit/dated_parametre_ipch.json` (schéma `contracts/dated_parametre_ipch.v1.json`). Guide champs : `docs/produit/dated_parametre_ipch.md`.

Tant que `expires_on` est **null**, la fiche `ck.inflation.ea_energy_aat_neig_services_2025_2026` n’entre pas au registre.

Pour l’importer en **candidate** seulement :

1. Renseigner `expires_on` au format `YYYY-MM-DD` (date lue sur la source primaire, jamais inventée).
2. Renseigner `source` (référence textuelle : document, métadonnée de série, passage).
3. Renseigner `recorded_at` (horodatage UTC de la saisie humaine, ISO).

Ensuite : rebuild pilote sur le corpus déposé (pins actifs) ; le communiqué Eurostat du 2026-11-18 sert de **source primaire datée** (KC-06 critique) ; les séries taux (`RCH_A`) et contributions (`prc_hicp_ctr`) s’y rattachent aussi. Mettre à jour l’écran de revue déposé et les empreintes stables avant toute validation.

Vérification outillage (sans corpus pour la garde datée) :

```bash
export PYTHONPATH=src
python3 scripts/pilot_e15_dated_parcours_guard.py   # parcours_ready + skip_reason
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_e15_post_dated_verify.sh
```

Synthèse E-15 / vague 1 : `docs/produit/pilot-e15-statut-vague1.md`.

## Décisions de revue (six fiches)

Scripts (avec `ASSET_IA_CORPUS_ROOT` et `PYTHONPATH=src`) : `bash scripts/pilot_hicp_checks.sh` (six blocs JSON) ou `pilot_hicp_checks_bundle.py --combined`, `pilot_e15_status.py` / `pilot_e15_gate.py` / `pilot_e15_progress.py` / `pilot_e15_next_action.py` / `pilot_e15_prepare_decision.py` (lecture seule / prepare sans append), `pilot_e15_human_actions.py`, `pilot_dated_parametre_status.py` (fiche datée produit), `pilot_review_index.py`, `pilot_review_decision.py`, `pilot_review_journal_append.py` (`--dry-run` avant écriture), `pilot_review_journal_status.py`. Guide pas à pas : `docs/produit/pilot-revue-workflow.md`. Contrôle empreintes seul : `scripts/verify_hicp_deposited_screen.py` ; dépôt encore vierge : ajouter `--pristine-deposited`. Le `task_id` peut reprendre celui de la réponse `orchestrator.task.create` (`pilot_task: hicp_surveillance`, champ `task_id` du message de statut). Le même rebuild expose `coverage.review_journal` dans ce parcours et dans `collect(..., pilot_corpus_root=…)`.

Les scripts de décision et le journal n'acceptent pas `valider` dans le périmètre pilote actuel (garde-fou sans fiche `validated`). Seuls `rejeter` et `complements` sont proposés en CLI. Ne pas éditer le journal à la main : une ligne `valider` y ferait échouer le rebuild.

Rebuild sur le corpus déposé, puis :

```bash
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
PYTHONPATH=src python3 scripts/pilot_review_index.py
```

Le JSON `review_packets` liste l’empreinte à citer dans chaque `knowledge.review.decision` (`packet_hash`). Pour une fiche **under_review** :

```bash
PYTHONPATH=src python3 scripts/pilot_review_decision.py \
  --item-id ck.inflation.contribution_to_hicp \
  --decision rejeter \
  --task-id task-202611250001 \
  --checklist tests/fixtures/pilot_checklist_rejeter.json
```

La checklist doit respecter `contracts/pilot_review_checklist.v1.json` (sept booléens, pas de clé extra). Exemples : `tests/fixtures/pilot_checklist_rejeter.json`, `pilot_checklist_valider.json` (ce dernier uniquement si vous validez réellement une fiche).

Après relecture du JSON, vérifier sans écrire :

```bash
PYTHONPATH=src python3 scripts/pilot_review_journal_append.py \
  --dry-run --message /chemin/vers/decision.json
```

Chaîne recommandée avant la première ligne écrite : `pilot_e15_operator_snapshot.py`, puis `bash scripts/pilot_hicp_checks.sh`, décision JSON (`prepare_decision` si `next_action` = revue), puis `--dry-run` (parcours **X**).

Puis **journaliser** sur le corpus déposé (pas dans le dépôt git) :

```bash
PYTHONPATH=src python3 scripts/pilot_review_journal_append.py \
  --message /chemin/vers/decision.json
```

Fichier créé ou enrichi : `$ASSET_IA_CORPUS_ROOT/notes/pilot_review_journal.jsonl`. L’append vérifie que l’empreinte du message correspond à `review_packets` (`pilot_review_index.py`). État du journal :

```bash
PYTHONPATH=src python3 scripts/pilot_review_journal_status.py
```

Au rebuild suivant, les décisions sont rejouées si l’empreinte `packet_hash` correspond encore. ADR-0022.

Le preflight signale `review_journal_hints` : `stale_item_ids` (empreinte journal ≠ paquet courant, à re-décider) et `historical_item_ids` (ligne déjà rejouée ou fiche hors revue).

Alternative équivalente : envoyer le même JSON via `AssetIA.handle` dans une session qui persiste le journal — le chemin supporté en pilote est le journal sur corpus.

## Thème (rappel)

Question et détail des composantes : `docs/produit/theme.json`. Client : aucun, pilote.

## Déposé

`/Users/gab/Documents/asset-ia-corpus/sd/` :

- Transcription du 2026-11-23, conservée : `hicp_ea_2025-09_2026-09_PARTIEL.csv` (7 mois) et `hicp_ea_weights_2026.csv` (alimentation 189,4 ‰). Les poids 2026 ne s'appliquent pas à 2025-09.
- Téléchargement du 2026-11-25 : taux `prc_hicp_minr`, contributions `prc_hicp_ctr`, poids 2025-2026 `prc_hicp_iw`, indice 2015=100 `prc_hicp_minr_i15` (décembre 2023 à septembre 2026), poids 2024-2026 `prc_hicp_iw_2024_2026`.
- Contrôle d'additivité : `controle_2026-11-25.json`. Contrôle différentiel Ribe : `controle_differentiel_2026-11-25.json`.

Écarts signalés, non corrigés : énergie septembre 2026 (communiqué 18,9 % et 1,71 point ; fichier 19,0 % et 1,72 point) ; deux contributions dont le centième publié n'est pas retrouvé (services 2025-01, biens industriels hors énergie 2025-06). Aucun écart ne dépasse 0,01 point.

Brouillon interne **non publiable**, archivé : `notes/note_hicp_2026-11-25.md`, revue `notes/revue_2026-11-25.json`, archive `notes/archive_2026-11-25.json`. Relecture du 2026-11-25 : 21 mois OK avec EA20→EA21 et ECOICOP v2 ; 4 écarts acceptés sans correction ; checklist Core Knowledge non cochée ; aucune fiche validée.

Citations déposées après l'archive, hors série (`notes/citations_2026-11-25.json`) : Bulletin économique BCE n° 7/2026, projections BCE de septembre 2026, glossaire IPCH, communiqués Eurostat du 16 octobre et du 18 novembre 2026. Le communiqué du 18 novembre confirme la révision de l'énergie en septembre (18,9 % / 1,71 point vers 19,0 % / 1,72 point) et publie un autre agrégat, « all-items excluding energy » (2,3 % en septembre 2026). Octobre 2026 n'entre pas dans la série. Le libellé « All-items excluding: energy » est cité seul, sans les taux du tableau, comme contexte de la règle qui le distingue de la somme des trois composantes. L'archive n'est pas réécrite.

Communiqués supplémentaires (`notes/communiques_2026-11-25.json`) : septembre à décembre 2025, et août 2026. Le communiqué du 17 décembre 2025 annonce qu'au 4 février 2026 l'IPCH passe à l'ECOICOP version 2 alignée sur la COICOP 2018, inclut les jeux de hasard, et change de base en 2025=100. La série déposée reste en indice 2015=100 (`I15`) ; elle n'est pas réécrite. La phrase du 17 décembre 2025 est un passage, contexte de la règle de rupture, qui reste candidate.

Suite (`notes/communiques_suite_2026-11-25.json`) : résultats complets de janvier à août 2025, et, pour janvier à juillet 2026, l'estimation rapide et les résultats complets, plus l'estimation rapide d'août 2026. Les communiqués de janvier et février 2026 écrivent que la base « is also updated to 2025=100 ». Ces deux phrases sont un contexte de la règle de rupture. Cette phrase est absente du communiqué complet de mars 2026, qui est refusé comme annonce. La série déposée n'est pas changée.

Brouillon v2, non relu, non publiable : `notes/note_hicp_2026-11-25-v2.md`. Il liste les citations déposées et ne reprend pas le tableau. L'archive du 2026-11-25 reste celle de la v1. Reste absent : un document interne (dossier vide).

## Documents Library

Déposés, hors série : manuel IPCH, page produit du manuel (`published_on` 2024-02-28) et son texte extrait (`notes/manuel_texte_2026-11-25.json`), contributions et taux dans `sd/`, communiqués de la période, Bulletin économique BCE, projections de septembre 2026, glossaire IPCH, agrégat différent du 18 novembre 2026. Revue v2 du 2026-11-25 : `notes/revue_v2_2026-11-25.json`. Les quatre décisions sont oui. L'archive du tableau reste `notes/archive_2026-11-25.json`. L'archive de la v2 est `notes/archive_v2_2026-11-25.json`. Aucune fiche validée.

Encore absent : document interne, seulement s’il existe déjà.

## À collecter — Source Data (`sd/`)

| Fichier type | Contenu |
|---|---|
| taux annuels IPCH | série zone euro, janv. 2025–sept. 2026 |
| poids | poids des composantes, même classification |
| contributions publiées | points de contribution des 4 postes (et métadonnées EA20/EA21, version classification) |

Octobre 2026 flash : **ne pas** inclure, ou fichier séparé étiqueté `provisional`.

## Critère S9.2

Fiches critiques validées : **non tenu** jusqu’à revue humaine.
