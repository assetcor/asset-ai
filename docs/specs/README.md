# Spécifications

Copies Markdown des documents Word. Le Word reste la référence de lecture. Revue S10.6 : `registre-v.json`, `ecarts.json`.

## Annexe B

| Attendu | Fichier dans ce dépôt |
|---|---|
| `00_guide_maitre_*.md` | `00_guide_maitre_p0.md` … `p9.md` et `00_guide_maitre_annexes.md` |
| `aqe_catalogue_de_reference.md` | `AQE_Catalogue_de_reference.md` |
| `aqe_reference_catalog_en.md` | `AQE_Reference_Catalog_EN.md` |
| `akb_module1_asset_play_reports.md` | `AKB_Module1_Asset_Play_Reports.md` |
| `akb_module2_research_library.md` | `AKB_Module2_Research_Library.md` |
| `akb_module3_core_knowledge.md` | `AKB_Module3_Core_Knowledge.md` |
| `akb_module4_governance_indexing.md` | `AKB_Module4_Governance_Indexing.md` |

Extraits AQE complémentaires : `AQE_Partie_A_et_J.md`, `AQE_Famille_1.md`.

## État

Les API externes (FRED, Marketaux, modèles) ne sont pas branchées. Modules 1 à 3 tenus hors amorçage vague 1. Phase 10 close. Parcours A–F e2e tenus ; pilote IPCH H–Z + E-15 + vague 1 (ADR **0024** SD ouvert) : écart **E-15** dans `ecarts.json` — levée outillage (journal **6/6**, cycle 17/12) ; compteurs pytest **1041/16** (`pilot_pytest_full.sh`, log + exit code) ; handoff KC `docs/produit/pilot-handoff-publication-kc.md` ; routine `docs/produit/pilot-operateur-quotidien.md`, vérif écart `bash scripts/pilot_ecarts_e15_check.sh`, preflight `pilot_vague1_publication_preflight.sh`. Corpus `ASSET_IA_CORPUS_ROOT`, `docs/produit/pilot-revue-workflow.md`. Contrats pilote : dashboard (+ addendum `docs/decisions/ADR-0023-addendum-vague1-contrats-dec2026.md`), preflight, verify, journal `pilot_review_journal_summary`. Partie 5–9 close. Annexes A et B tenues. Vague 1 non validée. Rapports : `docs/rapports/`.
