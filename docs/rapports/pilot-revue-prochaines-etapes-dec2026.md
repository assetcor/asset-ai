# Pilote revue — prochaines étapes (après synthèse déc. 2026)

**Mise à jour 17/12/2026** : journal **6/6** (`complements`), cycle daté bouclé, écran `revue_file_empreintes_stables_2026-12-17.html`. Les étapes ci-dessous sont **historiques** (pré-clôture) ; suite opérateur : `pilot-prochaines-actions-humaines.md`, publication vague 1 selon specs.

**Lecture seule** pour l’agent ; écritures corpus / journal **uniquement sur ordre humain explicite**.

Synthèse détaillée : [`pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md`](pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md).  
Annexe fiches #2–#5 et #3 : [`pilot-revue-synthese-fiches-2-4-5-3-appendix-dec2026.md`](pilot-revue-synthese-fiches-2-4-5-3-appendix-dec2026.md).

## Ordre produit recommandé

1. **Datée** `expires_on` **2026-12-17** — lire Eurostat ; mettre à jour `docs/produit/dated_parametre_ipch.json` **seulement** si la source publie une nouvelle échéance (pas de date inventée). Procédure : §D de la synthèse, `vague1-dated-expiry-operateur.md`.
2. **Fiche #1** — relecture écran + grille S5.2 (synthèse §A) ; signature worksheet corpus ; append si assumé.
3. **Fiches #2, #4, #6** (règles) — `vague1-revue-regles.md` ; dry-run batch : `bash scripts/pilot_vague1_rules_dry_run.sh --prefix 2026121514`.
4. **Fiche #5** (définition) — `vague1-revue-definition.md` ; `task-202612151415`.
5. **Fiche #3** (contribution) — après #1 (et SD déjà **option A** sur corpus) ; checklist ADR : `notes/pilot_checklist_complements_contribution_worksheet_2026-12-15.json` ; `task-202612151413`.
6. **E-15 journal 0/6** — optionnel, distinct : `pilot-e15-levée-express.md`.

## Fiche #1 — commandes (quand checklist signée)

Vérifier signature (7 champs `true`) :

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
python3 -c "
import json; from pathlib import Path
p = Path('$ASSET_IA_CORPUS_ROOT')/'notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json'
c = json.loads(p.read_text())
print(sum(c.values()), '/', len(c), 'true')
"
```

Dry-run (déjà OK) :

```bash
bash scripts/pilot_vague1_review_step.sh --task-id task-202612151411 --dry-run \
  --checklist notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json
```

Append réel — **humain uniquement** :

```bash
bash scripts/pilot_vague1_review_step.sh --task-id task-202612151411 --write \
  --checklist notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json
```

Guide worksheet : `docs/produit/vague1-revue-fiche1-checklist-corpus.md`.

## Fiche #6 — préparation (pas de fichier corpus créé par l’agent)

Écran : même HTML, section *Libellé des composantes non énergétiques*. Grille S5.2 : synthèse §B.

À créer / signer sur corpus quand tu relis (modèle identique à #1) :

`notes/pilot_checklist_complements_non_energy_components_label_2026-12-15.json`

Dry-run :

```bash
bash scripts/pilot_vague1_review_step.sh --item-id ck.inflation.non_energy_components_label \
  --task-id task-202612151416 --dry-run
```

## SD énergie (ADR-0024)

- **Option A** enregistrée : `notes/adr_0024_worksheet.json` — ne pas corriger PARTIEL sans ordre **option B**.
- Relecture comparative : synthèse §C.

## Vérifications lecture seule (agent)

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_ecarts_e15_check.sh
python3 scripts/pilot_vague1_dated_expiry_hint.py
bash scripts/pilot_prochaines_actions.sh
```

## Décisions qui restent humaines

Voir liste §E de la synthèse (signature S5.2, append, `dated_parametre_ipch.json`, option B SD, E-15 optionnel).