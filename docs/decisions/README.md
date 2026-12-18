# Décisions

Toutes les ADR du guide 8.3 (0001–0015) sont tranchées ou remplacées (0014 → 0017). Extras : 0016 à 0023.

| ADR | Sujet | Décision | Bloque |
|---|---|---|---|
| 0001 | Base de l'AKB | Projet séparé — 16 novembre 2026 | S1.1 |
| 0002 | Plan et région | Dev constaté `eu-west-1` | S1.1, S10.2 |
| 0003 | Langage AQE | Python 3.9 dans ce dépôt — 18 novembre 2026 | S2.1 |
| 0004 | Cadre d'orchestration | Sur mesure (`loop.py`) — 17 novembre 2026 | S7.1 |
| 0005 | Rôles humains | Porteur seul en V1 — 17 novembre 2026 | S1.5, S5.2 |
| 0006 | Registre des sources | `gov_sources` — 18 novembre 2026 | S1.7 |
| 0007 | Langue canonique | Texte FR, clés EN — 17 novembre 2026 | S5.1 |
| 0008 | Instructions IA de code | AGENTS.md court + skills — 18 novembre 2026 | S0.3 |
| 0009 | Échec d'invariant | Bloquer — 16 novembre 2026 | S3.5 |
| 0010 | Statuts AQE | Marquée, stricte K08/K09 — 17 novembre 2026 | S6.5, S5.7 |
| 0011 | Licences | Pas de source restreinte — 17 novembre 2026 | S4.0 |
| 0012 | Revue des connaissances | Écran HTML minimal — 17 novembre 2026 | S5.3 |
| 0013 | Conservation | Pas de purge en V1 — 18 novembre 2026 | S1.4, S7.2 |
| 0014 | Premier cas Bitcoin | Remplacée par ADR-0017 | S8.4 |
| 0015 | Canal d'alerte | Journal d'incidents — 18 novembre 2026 | S1.8 |
| 0016 | Vocabulaires Core Knowledge | 13 types, 2 axes — 17 novembre 2026 | S5.0 |
| 0017 | Bitcoin 24 h | Intervalle de log-rendement, fixture — 18 novembre 2026 | S8.4 |
| 0018 | Montée Python | Avant toute lib de calcul ; cible non choisie — 18 novembre 2026 | S2.1 |
| 0019 | Cadre V1 | Cron local, FTS, fixture BTC, K12 interne, Phase 11 fermée — 18 novembre 2026 | S9.1 |
| 0020 | Premier rapport Research | Macro zone euro, contributions IPCH, pilote — 18 novembre 2026 | S9.1 |
| 0021 | Parcours H pilote IPCH | Surveillance e2e, empreintes déposées — 7 décembre 2026 | Matrice 7.1, S9.1 |
| 0022 | Journal revue pilote IPCH | `notes/pilot_review_journal.jsonl` sur corpus — 7 décembre 2026 | S9.2, revue humaine |
| 0023 | Contrats JSON CLI pilote | Schémas stdout + `revue_shared_from_build` — 8 décembre 2026 | Matrice 7.1, S9.2 |
| 0024 | Écarts transcription SD pilote | **Ouvert** — options A/B ; `pilot_vague1_sd_decision_hint.py` | Vague 1 contribution |
| — | Addendum 0023 (vague 1) | `ADR-0023-addendum-vague1-contrats-dec2026.md` | Contrats dashboard |
