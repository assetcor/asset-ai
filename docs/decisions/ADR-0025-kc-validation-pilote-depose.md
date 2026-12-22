# ADR-0025 — Persistance `validated` KC sur corpus pilote déposé

## Statut
**Proposé** (2026-12-22) — à trancher par un humain avant tout outillage ou levée du garde-fou rebuild.

## Contexte
La campagne publication KC vague 1 ([`vague1-publication-operateur.md`](../produit/vague1-publication-operateur.md)) suppose que le relecteur pose **`validated`** (spec Core Knowledge §8.3, ADR-0012 / KC-17). Sur le pilote IPCH déposé :

- Le journal E-15 [`notes/pilot_review_journal.jsonl`](ADR-0022-journal-revue-pilote-ipch.md) n’accepte que **`complements`** et **`rejeter`** (ADR-0022).
- Après gate **clear**, les six fiches sont en **`candidate`** au rebuild ; `kc_validated_count` du preflight reste **0** (écarts E-15 : « aucune fiche validated (pilote) »).
- `build_pilot_candidates` refuse toute fiche **`validated`** : garde-fou *« une fiche a été validée »*.

Résultat : relecture écran + worksheets S5.2 **7/7** peuvent être complètes sans que le pilote ne reflète jamais un `validated` KC, ni `publishable` pilote associé.

## Objectif
Permettre à un **humain validation** d’enregistrer `knowledge.review.decision` / `valider` de façon **persistante** sur `ASSET_IA_CORPUS_ROOT`, rejouée au rebuild, **sans** rouvrir la validation pilote via le journal E-15 ni contourner KC-10 / KC-17.

## Options (non tranchées par l’agent)

| Id | Option | Idée | Avantages | Risques / coût |
|----|--------|------|-----------|----------------|
| A | **Journal KC séparé** | `notes/pilot_kc_validation_journal.jsonl` ; schéma dérivé de `pilot_review_journal_entry` avec `decision: valider` uniquement ; CLI dédiée (`append` après dry-run) ; rejeu **après** journal E-15 ; levée ciblée du garde-fou « aucune fiche validated » **si** validé via ce journal | Séparation nette E-15 vs publication KC ; aligné ADR-0022 | Nouveau contrat + tests ; `evidence_coverage` / écran déposé à adapter si statut `validated` |
| B | **Élargir le journal existant** | Autoriser `valider` à l’append via **un seul** script distinct de `pilot_review_decision_from_corpus` (garde-fou E-15 inchangé) | Un seul fichier journal | Mélange sémantique cycle E-15 et campagne KC ; rejeu ordre des lignes à documenter |
| C | **Hors corpus pilote** | `validated` uniquement en base AKB prod ; preflight lit une source externe | Pilote reste « jamais validated » | Double vérité corpus / prod ; hors périmètre pilote IPCH déposé |

## Prérequis techniques (toute option A ou B)
- Checklist **7/7 true** et `packet_hash` = empreinte écran 17/12 (`SCREEN_DIGESTS`).
- Acteur **`validation`** ; message validé par schéma `knowledge_review_decision.v1.json`.
- Après rejeu : mettre à jour les vues (`coverage`, preflight, `kc_validated_count`) ; revoir garde-fous AQE / `verify_deposited_screen` si une fiche validée change l’écran attendu.
- Mettre à jour `ecarts.json` E-15 : libellé « aucune fiche validated (pilote) » devient conditionnel ou remplacé par compteur attendu post-campagne.

## Conséquences attendues (après acceptation humaine)
- Outillage : dry-run obligatoire avant append ; **aucun** `valider` dans `pilot_review_decision.py` historique E-15.
- Opérateur : [`vague1-publication-operateur.md`](../produit/vague1-publication-operateur.md) § décision `validated` pointe vers la procédure retenue.
- Tests : e2e déposé avec **0** puis **1** `validated` ; `pilot_release_check` inchangé ou étendu selon option.

## Références
- ADR-0022 — journal revue pilote (complements / rejeter)
- ADR-0005 — rôle `validation`
- ADR-0012 — revue connaissances
- [`pilot-handoff-publication-kc.md`](../produit/pilot-handoff-publication-kc.md)