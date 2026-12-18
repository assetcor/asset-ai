# Rapport — cycle fiche datée IPCH (2026-12-17)

Étape : pilote vague 1 / KC-06 — publication Eurostat du 17 décembre 2026.

Résumé : dépôt corpus (communiqué, euro-indicators, CSV `prc_hicp_minr` / `prc_hicp_ctr`, MANIFEST), comparatif millésime sans écart sur janv.–sept. 2026, mise à jour `dated_parametre_ipch.json` (`expires_on` 2027-01-19 lue sur la source), post-datée E-15 en phase **clear**.

Fichiers créés ou modifiés :

- Corpus : `documents/eurostat/releases/2-17122026-ap.html`, `documents/eurostat/euro_indicators_2026-12-17.html`, `sd/prc_hicp_*__eurostat__2026-12-17.csv`, lignes `sd/MANIFEST.jsonl`.
- Produit : `docs/produit/dated_parametre_ipch.json`, `dated_parametre_ipch.en_attente.md`, `pilot-prochaines-actions-humaines.md`, `vague1-revue-dated.md`.
- Code : `dated_parametre_pending.py`, `pilot_hicp_sd_reverify.py` (millésime courant 2026-12-17).

Tests ajoutés : aucun. Résultats ciblés : `test_dated_parametre*.py`, `test_pilot_dated_vintage_compare.py`, `test_pilot_hicp_sd_reverify.py` — à exécuter après pull.

Critères d'acceptation :

| Critère | Statut |
|---------|--------|
| Communiqué + CSV déposés avec `retrieved_on` réel | OK |
| MANIFEST avec empreintes | OK |
| Comparatif ancien/nouveau janv.–sept. 2026 | OK (`diff_count: 0`) |
| `expires_on` non inventée (lu sur communiqué) | OK (`2027-01-19`) |
| `pilot_e15_post_dated_verify.sh` | OK |

Pièges traités : téléchargement Eurostat via SDMX 2.1 filtré EA (évite dump 3.0 incomplet).

Écarts avec la spécification : aucun sur la fenêtre fiche ; oct./nov. 2026 hors cutoff sept. 2026.

Points à vérifier restants : publication complète du **2027-01-19**.

Rebuild post-17/12 : **fait** — `pilot_governance()` (collecte ≥ `recorded_at` datée), pin daté `2-17122026-ap.html`, écran `revue_file_empreintes_stables_2026-12-17.html`, `SCREEN_DIGESTS` et `packet_hash` journal alignés (`hicp_euro_area` : empreinte séquentielle après cinq `complements`).

Questions : aucune bloquante.

Décisions à documenter (ADR) : aucune nouvelle (ADR-0024 inchangée).