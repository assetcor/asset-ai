# Handoff agent → relecteur KC (vague 1, déc. 2026)

Chaîne **outillage** close côté agent. Prochaine étape **métier humaine** uniquement.

## Vert technique (re-vérif ~5 min)

```bash
export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus
bash scripts/pilot_release_check.sh
# optionnel ~5 min : bash scripts/pilot_release_check.sh --with-e2e-key
```

Attendu : `ready_for_kc_publication_review: true`, empreintes ×6 **complete**, ecarts **1049/16** (quick, 21/12), `publishable` false.

## Campagne relecture

1. Parcours imprimable : **`vague1-publication-relector-parcours.md`** ; table vivante : **`vague1-publication-operateur.md`**.
2. Worksheets S5.2 seules (rapide) : `python3 scripts/pilot_vague1_corpus_checklists_status.py`. Table complète (~1 min) : `pilot_vague1_publication_relector_brief.py` ; JSON empreintes : `pilot_vague1_publication_packet_index.py`.
3. Fiche datée `ck.inflation.ea_energy_aat_neig_services_2025_2026` : règle **`vague1-revue-dated.md`** (hors journal E-15).
4. SD ADR-0024 : option A documentée ; 2 `transcription_gaps` stables sur **contribution** — décision avant ou pendant revue.
5. Après chaque `validated` KC : `bash scripts/pilot_ipch_readonly_suite.sh`.
6. **Blocage outillage** : persistance `valider` sur corpus déposé — voir **ADR-0025** (proposé, 22/12) ; jusqu’à acceptation, relecture + worksheets suffisent côté dépôt mais `kc_validated_count` ne bouge pas.

## Hors scope agent (sauf ordre explicite)

- Poser `validated` en base KC
- Append journal pilote, `expires_on`, correction SD corpus
- Push remote / nouveau commit sans ordre

Surveillance calendaire : **expires_on 2027-01-19** (`pilot_vague1_dated_expiry_hint.py`).