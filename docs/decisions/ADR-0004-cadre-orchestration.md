# ADR-0004 — Cadre d’orchestration

## Statut
Décidé le 17 novembre 2026 : circuit sur mesure (`loop.py` / `AssetIA`). Reprise à S7.1 après « ok continue ».

## Contexte
V-AR-05 : sur mesure, LangGraph ou SDK. Bloque S7.1.

## Décision
**Sur mesure.** Un circuit Python interne (`AssetIA.handle`) route des messages JSON validés. Pas de LangGraph. Pas de SDK d’agents.

- Classification par **règles écrites** (clé `ck.`, calcul, question à préciser). Aucun appel de modèle : la passerelle reste refusante.
- Modes `automatique`, `standard`, `premium` : plafond de coût `0` tant que les fournisseurs ne sont pas branchés (V-AR-01).
- Manifeste d’analyse créé par l’acteur `orchestrator`.
- Parcours A sans LLM.

## Conséquences
- Un changement de cadre (LangGraph, SDK) exige une nouvelle ADR.
- Source Data et les alias de modèles restent non branchés.
