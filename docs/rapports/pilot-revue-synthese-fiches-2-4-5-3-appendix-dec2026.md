# Annexe — dossiers relecture fiches #2, #4, #5, #3 (lecture seule)

**Date** : 2026-12-16. **Écran** : `notes/revue_file_empreintes_stables_2026-11-25.html`.  
**Complète** : [`pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md`](pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md) (#1 et #6 détaillés).

Légende avis : **C** conforme · **V** à vérifier (œil humain) · **SO** sans objet (champ non applicable à une règle sans calcul / sans `expires_on`).

---

## Fiche #2 — `ck.inflation.classification_break`

**Titre écran** : *Rupture de classification IPCH*  
**Énoncé** : signaler toute rupture lue dans les métadonnées des jeux déposés ; ne pas lisser.  
**Limites** : la rupture se signale ; elle ne se lisse pas.  
**Empreinte** : `921c112725460b04ca920eaf158ab95bb5bc229c17ea805b1344a6a6d8cbf1f0`  
**Preuves clés (Lu)** : communiqués Eurostat **2025-12-17**, **2026-02-25**, **2026-03-18** (passages « changes to the HICP » / pre-announcement) — URLs `2-17122025-ap`, `2-25022026-ap`, `2-18032026-ap`.

| Champ S5.2 | Constat | Preuve | Contrôle | Avis |
|------------|---------|--------|----------|------|
| provenance | Trois vagues contexte + documents soutien, empreintes passages | HTML section | Lu | **C** |
| qualite_source | Eurostat palier 1, conditions 2026-11-17 | HTML | Lu | **C** |
| coherence | Aligné `theme.json` `classification.on_break` | `theme.json` | Lu | **C** |
| reproductibilite | Aucun cas déclaré (règle) | Écran | Lu | **SO** |
| limites | Explicites | Écran | Lu | **C** |
| date_validite | Expiration absente sur règle | Écran | Lu | **SO** ; **V** cohérence avec annonces ECOICOP / série 2015=100 déposée |
| separation_faits | `under_review`, pas de chiffre dans énoncé | Écran | Lu | **C** |

**task-id dry-run** : `task-202612151412`

---

## Fiche #4 — `ck.inflation.cutoff_september_2026`

**Titre écran** : *Coupure de la série IPCH*  
**Énoncé** : septembre 2026 inclus ; récupération enregistrée ; octobre (flash) exclu ou provisoire.  
**Empreinte** : `b86bf8ef8e1b250798b743a20594609de87735312a1a94ed9c8863902530c309`  
**Preuve clé** : communiqué **2026-10-16** (`2-16102026-ap`), passage « Revisions and timetable ».

| Champ S5.2 | Constat | Preuve | Contrôle | Avis |
|------------|---------|--------|----------|------|
| provenance | Contexte + document 16/10/2026 | HTML | Lu | **C** |
| qualite_source | Eurostat palier 1 | HTML | Lu | **C** |
| coherence | = `theme.json` `cutoff_rule` | `theme.json` | Lu | **C** |
| reproductibilite | Aucun cas (règle périmètre) | Écran | Lu | **SO** |
| limites | « Règle de périmètre » | Écran | Lu | **C** |
| date_validite | Pas d’`expires_on` sur règle | Écran | Lu | **SO** ; **V** que série pilote s’arrête bien à 2026-09 (SD / note) |
| separation_faits | Pas de taux dans la fiche | Écran | Lu | **C** |

**task-id** : `task-202612151414`

---

## Fiche #5 — `ck.inflation.hicp_euro_area`

**Type** : `definition` · niveau leger.  
**Énoncé** : IPCH zone euro, composition EA20/EA21, méthodologie Eurostat.  
**Empreinte** : `375bc4ed46878a689d6c48bb865112e74f1d38debf2c6eb8be6e395eb1a0c477`  
**Preuves notables (Lu)** : manuel Eurostat 8.6.3 p.279 (`doc-2026-762936`) ; glossaire BCE ; jeux SDMX RCH_A composantes ; communiqué 18/11 contexte.

| Champ S5.2 | Constat | Preuve | Contrôle | Avis |
|------------|---------|--------|----------|------|
| provenance | Manuel + BCE + séries Eurostat listées | HTML | Lu | **C** |
| qualite_source | ecb + eurostat, paliers/licences cités | HTML | Lu | **C** |
| coherence | Limites « pas prévision / pas causalité » | Écran + `vague1-revue-definition.md` | Lu | **C** |
| reproductibilite | Pas de golden déclaré sur la définition | Écran | Lu | **SO** (définition textuelle) |
| limites | Bloc limites écran | HTML | Lu | **C** |
| date_validite | Expiration absente | Écran | Lu | **SO** |
| separation_faits | Définition candidate, pas validée | Statut écran | Lu | **C** |

**Fixture** : `tests/fixtures/pilot_checklist_complements_definition_worksheet.json` (brouillon tout `true` — **à décocher** si non justifié, voir guide définition).  
**task-id** : `task-202612151415`

---

## Fiche #3 — `ck.inflation.contribution_to_hicp`

**Type** : `methode` · cas golden **déclaré** et **rejoué passé** (écran).  
**Énoncé** : contribution publiée ou recalcul AQE ; différentiel = arrondi seul.  
**Empreinte** : `6f85688efcc595ad50baff396047953cc804a1ad46563c48e240ee6dbbef9a04`  
**Preuves** : `f14.hicp.annual_contribution`, golden JSON, `sd/controle_differentiel_2026-11-25.json`, jeux calcul PC_PNT/I15/IW.

| Champ S5.2 | Constat | Preuve | Contrôle | Avis |
|------------|---------|--------|----------|------|
| provenance | Méthode + golden + contrôle épinglé + CSV | HTML + chemins écran | Lu | **C** |
| qualite_source | Eurostat + manuel calcul | HTML | Lu | **C** |
| coherence | `uses` définition IPCH ; énoncé arrondi | HTML | Lu | **C** |
| reproductibilite | Golden passé ; **SD transcription gaps** 2 (énergie 09/2026) documentés | `pilot_vague1_sd_decision_hint.py` ; ADR-0024A corpus | Lu | **V** : assumée si checklist ADR `reproductibilite: true` ; sinon **non C** |
| limites | « Pas de soustraction improvisée » | Écran | Lu | **C** |
| date_validite | Pas sur méthode | Écran | Lu | **SO** |
| separation_faits | Chiffres uniquement via AQE/SD, pas texte libre fiche | Écran | Lu | **C** |

**Checklist append** : `notes/pilot_checklist_complements_contribution_worksheet_2026-12-15.json` (ADR-0024A).  
**task-id** : `task-202612151413` — **après** #1 en ordre produit.

---

## Décisions humaines (annexe)

- Signer worksheets corpus pour #2, #4, #5, #3 (chemins à créer comme #1/#6 sauf contribution déjà sur corpus).
- **#3** : confirmer `reproductibilite` malgré gaps SD (option A) ou exiger correction PARTIEL (option B).
- Append `--write` fiche par fiche avec `task-id` ci-dessus.