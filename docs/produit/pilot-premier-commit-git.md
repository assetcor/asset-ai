# Pilote IPCH — premier commit git (dépôt `ai`)

Quand l’outillage et les tests sont verts, versionner le dépôt **sans** le corpus (`ASSET_IA_CORPUS_ROOT` reste hors dépôt).

## Avant commit (lecture seule)

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_ipch_readonly_suite.sh
bash scripts/pilot_ecarts_e15_check.sh
bash scripts/pilot_pytest_quick.sh    # ou full si release
```

Attendu : readonly **OK**, ecarts **OK**, `pilot_release_check.sh` **OK** ; compteurs `ecarts.json` (**1041/16** full).

## Ne pas committer

- `.env`, secrets, corpus pilote, `.pytest-*-last.log`
- Fichiers listés dans `.gitignore`

## Message de commit (suggestion)

Une ligne « pourquoi » : socle Asset IA + outillage pilote IPCH post-cycle 17/12 (E-15 levée, pytest documenté), sans validation KC métier.

## Après commit

- Publication vague 1 : **`vague1-publication-operateur.md`** (humain uniquement).
- Prochain cycle Eurostat : **~2027-01-19** (`pilot-prochaines-actions-humaines.md`).

**Fait (18/12/2026)** : `f979caa` — *Initial commit: Asset IA platform and IPCH pilot tooling.* Suite de commits sur `main` (parcours KC, ecarts **1041/16**).

**Push Cursor Origin** (interactif, hors agent) :

```bash
export PATH="$HOME/.local/bin:$PATH"
origin auth login
bash scripts/pilot_push_origin_main.sh asset-ia
```

Alternative : remote GitHub manuel puis `git push -u origin main`.

L’agent ne crée un commit **que** sur ordre explicite.