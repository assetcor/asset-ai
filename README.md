# Asset IA

Socle de gouvernance, moteur AQE (couches 0 à 2), module 1 (dépôt immuable + archivage Play) et module 2 (métadonnées Library). Les API externes ne sont pas branchées.

- contrats JSON : enveloppe de résultat, message, catalogue de payloads (Guide 6.3), codes d'erreur, demande de passerelle
- identifiants aux formats du module 4
- registre d'objets, relations, journal chaîné, exécutions, manifestes, prévisions, sources
- battements de surveillance ; les alertes sont journalisées, pas envoyées (canal encore ouvert)
- garde des classes de données et passerelle qui n'appelle aucun fournisseur
- circuit interne : `orchestrator.task.create` → concept (CK) ou AQE → enveloppe / restitution (chiffres hors enveloppe refusés) → manifeste (ADR-0004)
- AQE F1 : conventions, VAN/TRI/XNPV/XIRR/MIRR, Gordon, rendements, interpolation log-linéaire, solveurs
- AQE F10/F11 : quantiles Hyndman-Fan, moments, OLS (R² ajusté, VIF, DW), ADF/KPSS avec seuil sourcé, Ljung-Box, ARCH-LM, pipeline à sept étapes
- AQE F12 : Monte Carlo uniforme vs 1/2, antithétiques, n = (z·σ/ε)², graine reproductible (`sha256_counter`, pas PCG64)
- AQE F19 : ES historique (mesure principale), VaR rapportée jamais additionnée, Kupiec, Christoffersen, `confidence_status`
- AQE F20 : arbre de solveur, racine 1D certifiée, IIS de bornes ; LP/QP non branchés
- Routage déterministe (vocabulaire fermé, inventaire, préconditions, alternatives)
- Méthodes pivots : CAPM, Sharpe, duration, DCF FCFF, agrégats/ratios, Laspeyres/Paasche/Fisher
- Module 1 : AAI v3, T7, rattachement AQE
- Module 2 : métadonnées, PDF, FTS, études, relations, surveillance, jeu 30/30, OCR conditionnel (T-LB-05), sources institutionnelles T1 (T-LB-04), EDGAR T4 et presse T5
- Module 3 : fiches, revue, citations, `knowledge_ref` AQE, ADR-0010, alertes, indicateurs
- Recherche fédérée : Core Knowledge d’abord, puis Library ; droits avant classement ; pas de vecteur
- Validation : catalogue de contrôles, portes (enveloppe, citation, KC-05, T-GV-16) ; un agent ne valide pas
- Source Data : instantanés locaux rejouables (`sd.*`) ; pas d’HTTP
- Investigation : plan daté, recherche contradictoire obligatoire, étude `terminee` + relations / fiches candidates
- projet Supabase dédié, migrations `0000` à `0018`

Les décisions de la partie 8.3 restent ouvertes : `docs/decisions/README.md`. Rapports : `docs/rapports/`.

Pilote IPCH (corpus déposé hors dépôt, `ASSET_IA_CORPUS_ROOT`) : priorités `bash scripts/pilot_prochaines_actions.sh` ; index `docs/produit/pilot-produit-index.md` ; routine `bash scripts/pilot_ipch_readonly_suite.sh` ; handoff KC `docs/produit/pilot-handoff-publication-kc.md` ; détail `vague1-publication-operateur.md`. Écart **E-15** : gate levée, pytest **1041/16** (`pilot_pytest_full`, 18/12/2026) — `docs/specs/ecarts.json`.

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
export PYTHONPATH=src
export ASSET_IA_CORPUS_ROOT=~/Documents/asset-ia-corpus   # e2e pilote IPCH
bash scripts/pilot_pytest_full.sh                          # 1041/16 (~25–40 min) ; quick ~1038/16
```
