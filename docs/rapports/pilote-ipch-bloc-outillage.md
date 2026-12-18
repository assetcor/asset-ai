# Rapport — bloc outillage pilote IPCH (synthèse H–Z + E-15)

Étape : synthèse outillage ; guide opérateur E-15.

Résumé : outillage revue humaine sans `valider` auto ni `expires_on` inventé. Entrée : `bash scripts/pilot_hicp_checks.sh` (six JSON E-15 inclus : progression, next_action). Surfaces E-15 alignées : CLI, gate, orchestrateur `coverage`, indicateurs 7.6, parcours **W**. Guide : `docs/produit/pilot-ipch-operateur-e15.md`. Chaîne décision : index → décision → append `--dry-run` (**S**) → append. Huit empreintes `SCREEN_DIGESTS` tant que journal vide et paramètre daté non saisi.

Écart **E-15** : six décisions + `dated_parametre_ipch.json` = humain.

Parcours e2e pilote : **H–Z** (matrice 7.1). Verify `--pristine-deposited` (Z) pour dépôt vierge. ADR-0023 : contrats CLI.

Bloqué humain :

- `docs/produit/dated_parametre_ipch.json`
- `$ASSET_IA_CORPUS_ROOT/notes/pilot_review_journal.jsonl` (rejeter / complements, empreintes courantes)

Tests : parcours **Z** verify pristine. Suite : **903 passed, 1 skipped** (parcours K). Validées : aucune.