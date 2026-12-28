# Handoff agent → relecteur KC (vague 1, déc. 2026)

Chaîne **outillage** close côté agent. Campagne **`validated` KC × six** **clôturée** (23/12/2026, journal `notes/pilot_kc_validation_journal.jsonl`). Prochaine étape **métier humaine** : publication pilote / `publishable`, hors agent sauf ordre.

## Vert technique (re-vérif ~5 min)

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_release_check.sh
# optionnel ~5 min : bash scripts/pilot_release_check.sh --with-e2e-key
python3 scripts/pilot_vague1_publication_preflight.py | jq '.kc_validated_count, .publishable, .blockers'
```

Attendu : `ready_for_kc_publication_review: true`, `kc_validated_count: 6`, `kc_pending_validation_keys: []`, ecarts **1051/18** quick (24/12), **`publishable` false** (note / brouillon pilote — pas levé par le journal KC seul).

## Après campagne KC 6/6 — check-list opérateur

1. Sauvegarde corpus : `notes/backups/2026-12-24-kc-validation-closure/` (zip + `MANIFEST.json`).
2. Surveillance automatisée : `bash scripts/pilot_option_a_surveillance.sh --weekly` (ou `--quick` quotidien ; `--install-cron`).
3. Brief à jour : `python3 scripts/pilot_vague1_publication_relector_brief.py` ; empreintes E-15 : `pilot_vague1_publication_packet_index.py`.
4. **Ne pas** append journal KC sauf nouvelle version de paquet (empreinte ≠ écran 17/12).
5. Fiche datée `ck.inflation.ea_energy_aat_neig_services_2025_2026` : **`vague1-revue-dated.md`** (hors lot six).
6. SD ADR-0024 : option **A** ; 2 `transcription_gaps` stables — rien sauf ordre **B**.
7. **Option A retenue (déc. 2026)** : la note reste **brouillon interne** jusqu’au cycle Eurostat **19/01/2027** ; **ne pas** lever `publishable` ni modifier le pilote déposé d’ici là (`pilot_option_a_surveillance.sh`).
8. Décision **`publishable` / dépôt externe** (après janv. 2027 si ordonné) : specs module 3 + produit ; le rebuild pilote force encore `publishable: false` et `PUBLICATION = interne_brouillon` dans la note IPCH tant qu’aucune procédure publication n’est ordonnée.

## Campagne relecture (archive — terminée)

1. Parcours : **`vague1-publication-relector-parcours.md`** ; **`vague1-publication-operateur.md`**.
2. Validation KC : **ADR-0025** — `pilot_kc_validation_step.sh` (6 lignes `valider` sur corpus déposé).

## Hors scope agent (sauf ordre explicite)

- Poser `validated` en base KC
- Append journal pilote, `expires_on`, correction SD corpus
- Push remote / nouveau commit sans ordre

Surveillance calendaire : **expires_on 2027-01-19** (`pilot_vague1_dated_expiry_hint.py`).