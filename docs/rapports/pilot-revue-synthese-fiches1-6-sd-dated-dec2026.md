# Synthèse relecture pilote IPCH (lecture seule)

**Date de préparation** : 2026-12-16 (UTC).  
**Périmètre** : fiches #1 et #6, écarts SD énergie sept. 2026, fiche datée `expires_on`.  
**Corpus** : `ASSET_IA_CORPUS_ROOT` (dépôt local déposé).  
**Interdits respectés** : aucune écriture corpus, aucune checklist cochée, aucun append journal.

**Légende des contrôles**

| Tag | Signification |
|-----|----------------|
| **Lu** | Fichier ou sortie CLI ouverte / grep sur le dépôt |
| **Déduit** | Enchaînement documentaire ou code, sans relecture navigateur de l’écran live |
| **À l’œil (humain)** | Vérification visuelle navigateur ou note générée non rejouée ici |

---

## A. Fiche #1 — `ck.inflation.biens_hors_energie_label`

### A.1 Contenu écran pilote (source déposée)

**Écran de référence** : `notes/revue_file_empreintes_stables_2026-11-25.html`, section `<h2>Libellé biens hors énergie</h2>`. **(Lu)**

| Zone | Contenu |
|------|---------|
| Titres | FR : *Libellé biens hors énergie* ; EN : *Non-energy goods label* |
| Clé / version | `ck.inflation.biens_hors_energie_label`, v1.0, `regle_operationnelle`, `under_review`, niveau critique |
| Règle (énoncé) | Agrégat d’affichage seulement ; détail des **deux** composantes obligatoire ; jamais « biens industriels » seul ; **ce n’est pas** la somme des trois postes hors énergie. |
| Limites | Agrégat d’affichage. Pas l’inflation hors énergie d’Eurostat. |
| Expiration / vérif. | Absentes sur cette règle |
| Cas de référence | Aucun |
| Empreinte paquet | `ca083fa71843efe7701437744f89e7c685f959ce9d0e44394e04fab91fdda873` |
| KC-06 | Atteint ; source en soutien : eurostat |

**Preuves listées à l’écran**

1. Passage `doc-2026-229270-v1-p0001` (rôle **contexte**) — communiqué Eurostat **2026-11-18**, URL :  
   `https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-18112026-ap`  
   Collecté 2026-11-25T10:00+0100.

2. Document `doc-2026-229270` (rôle **soutient**) — même communiqué ; passages indexés (géographie, méthodes, révisions).

**Métadonnée dépôt liée** : `notes/libelles_display_2026-11-25.json` — libellé Eurostat `All-items excluding: energy`, `rates_stored: false`, liens contexte vers #1 et #6. **(Lu)**

**Règle produit** : `docs/produit/theme.json` → `components.biens_hors_energie` (formule ATC + biens ind. HE, exclut énergie et services). **(Lu)**

**Implémentation note** : `src/asset_ia/product/hicp_note.py` — libellé d’affichage et somme `alimentation_alcool_tabac` + `biens_industriels_hors_energie` (pas de services). **(Lu, code dépôt git)**

### A.2 Grille S5.2 — fiche #1

Échelle d’avis agent (proposition, **pas** décision humaine) : **conforme** / **à vérifier** / **non conforme**.

| Champ | Constat (agent) | Preuve | Contrôle | Avis agent |
|-------|-----------------|--------|----------|------------|
| **provenance** | Passages et document Eurostat 18/11/2026 alignés avec JSON libellés et section HTML ; empreinte paquet explicite ; `rates_stored: false` sur le contexte libellé. | HTML écran ; `libelles_display_2026-11-25.json` ; URL ci-dessus | Lu | **Conforme** (sous réserve que tu valides l’URL en navigateur) |
| **qualite_source** | Eurostat, palier 1, conditions copyright vérifiées 2026-11-17 sur les lignes preuve ; usage **contexte** de libellé, pas série recopiée dans la fiche. | Section preuves HTML | Lu | **Conforme** |
| **coherence** | Énoncé écran = `theme.json` + import `hicp_import.py` ; exclusion services et « trois postes » cohérente ; relation `supports` → définition IPCH. | `theme.json` ; écran ; `hicp_note.py` structure `parts` | Lu + **Déduit** pour rendu note réel | **À vérifier** : confirmer sur **note / écran live** que les **deux** lignes composantes apparaissent bien à côté du libellé agrégé |
| **reproductibilite** | Fiche **sans** cas de référence AQE déclaré (écran : « aucun ») ; règle de libellage, pas de calcul publié à rejouer pour cette clé. | Écran ; `pilot-checklist-s52-fr.md` (fixture toute false = test E-15) | Lu | **Conforme avec « sans objet calcul »** : pas de chaîne AQE à rejouer ; accepter N/A si tu assumes que la reproductibilité porte sur l’**affichage** (code note) et non sur un golden chiffré |
| **limites** | Limites explicites « agrégat d’affichage » et « pas Eurostat hors énergie ». | Écran + `theme.json` note | Lu | **Conforme** |
| **date_validite** | **Pas** d’`expires_on` sur cette règle (écran : expiration absente). Validité pilotée par périmètre janv. 2025 – sept. 2026 (`theme.json`). | Écran ; `theme.json` | Lu | **Sans objet pour `expires_on` de la règle** ; **à vérifier** alignement avec fiche coupure #4 et communiqués (pas de prolongation silencieuse au-delà de sept. 2026) |
| **separation_faits** | Statut `under_review` ; énoncé sans chiffre ; preuve contexte sans taux stockés pour le libellé. | Écran ; `libelles_display` | Lu | **Conforme** |

### A.3 Distinction vs Eurostat « All-items excluding: energy »

| | Fiche #1 | Eurostat (contexte) |
|--|----------|---------------------|
| Objet | Règle FR **biens hors énergie** = **2** composantes (ATC + biens ind. HE) | Ligne tableau **All-items excluding: energy** (libellé EN) |
| Services | **Hors** agrégat d’affichage #1 | Définition Eurostat propre (≠ somme des 3 contributions du pilote) |
| Taux sept. 2026 | **Non** porté par la fiche #1 (`rates_stored: false`) | Dans communiqué 18/11 : ligne agrégat, taux annuel sept. **2,3 %** (cellules tableau HTML ~l.5461–5462, fichier `documents/eurostat/releases/2-18112026-ap.html`) **(Lu)** |
| Lien sémantique | Limite : **pas** l’inflation hors énergie Eurostat | Citation dépôt `notes/citations_2026-11-25.json` : 2,3 % **n’est pas** la somme des contributions non énergétiques **(Lu)** |

---

## B. Fiche #6 — `ck.inflation.non_energy_components_label`

### B.1 Contenu écran (même fichier HTML)

Section `<h2>Libellé des composantes non énergétiques</h2>`. **(Lu)**

| Zone | Contenu |
|------|---------|
| Énoncé | Somme des **trois** contributions non énergétiques. Ce n’est pas l’inflation hors énergie d’Eurostat. Ne pas appeler cet agrégat « biens ». |
| Limites | Somme des trois contributions. Pas l’agrégat Eurostat hors énergie. |
| Empreinte | `333cf6406c87a3e7cd3d0a3e8efeaca574d2e96bcb532b8bb2e8b5647986a9e9` |
| Preuves | Même couple passage/document `doc-2026-229270` (18/11/2026) que #1 |

**Règle produit** : `theme.json` → `ipch_hors_energie` (ATC + biens ind. HE + **services**). **(Lu)**

### B.2 Grille S5.2 — fiche #6

| Champ | Constat | Preuve | Contrôle | Avis agent |
|-------|---------|--------|----------|------------|
| **provenance** | Idem #1 (même document, rôle contexte pour libellé Eurostat). | HTML ; `libelle_hors_energie_2026-11-25.json` (item #6) | Lu | **Conforme** |
| **qualite_source** | Idem #1. | HTML preuves | Lu | **Conforme** |
| **coherence** | Énoncé = somme **3** postes ; interdit d’appeler « biens » ; distinct de #1 (2 postes). | Écran ; `theme.json` ; `hicp_note.py` somme trois contributions hors énergie | Lu + Déduit | **À vérifier** sur note : libellé « contribution des composantes non énergétiques » ≠ ligne Eurostat |
| **reproductibilite** | Aucun cas déclaré ; règle de libellage. | Écran | Lu | **Sans objet calcul** (même logique que #1) |
| **limites** | Limite Eurostat explicite. | Écran | Lu | **Conforme** |
| **date_validite** | Expiration absente sur la règle. | Écran | Lu | **Sans objet `expires_on`** ; **à vérifier** périmètre sept. 2026 |
| **separation_faits** | `under_review` ; pas de chiffre dans l’énoncé ; taux Eurostat 2,3 % seulement en citation dépôt, pas dans la fiche. | `citations_2026-11-25.json` | Lu | **Conforme** |

### B.3 Différence avec « All-items excluding: energy »

- **Fiche #6** : somme des **contributions** ATC + biens ind. HE + services (points), agrégat **d’affichage** pilote.
- **Eurostat** : taux annuel sur ligne **All-items excluding: energy** (2,3 % en sept. 2026 dans le tableau du 18/11) — **autre objet statistique**.
- **Fiche #1** : sous-ensemble **sans services** ; ne doit **pas** être confondue avec la ligne Eurostat ni avec #6.
- Preuve textuelle dépôt : `citations_2026-11-25.json` entrée `decomposition_differente` **(Lu)**.

---

## C. Écarts SD énergie — septembre 2026

Source outillage : `pilot_vague1_sd_decision_hint.py` / `pilot_hicp_reverify_deposited_sd.py`. **(Lu)**  
Décision humaine antérieure : **ADR-0024 option A** (`notes/adr_0024_worksheet.json` sur corpus) — **non modifiée ici**.

### C.1 Tableau comparatif (2 écarts)

| Champ | Transcription partielle | CSV téléchargé 2026-11-25 | Communiqué 16/10/2026 | Communiqué 18/11/2026 |
|-------|----------------------|---------------------------|-------------------------|------------------------|
| **annual_rate_pct** (energy, 2026-09) | **18,9** — `sd/hicp_ea_2025-09_2026-09_PARTIEL.csv` l.34 | **19,0** — `prc_hicp_minr__eurostat__2026-11-25.csv` (NRG, RCH_A, 2026-09) | **18,9** — tableau HTML `2-16102026-ap.html` ~l.5558 | **19,0r** — tableau ~l.5557 + texte révision ~l.5674 |
| **contribution_pp** (energy, 2026-09) | **1,71** — PARTIEL l.34 | **1,72** — `prc_hicp_ctr__eurostat__2026-11-25.csv` l.43 (NRG, PC_PNT) | **1,71** — texte + tableau 16/10 ~l.5036, 5643 | **1,72r** — 18/11 ~l.5642, 5674 |

**MANIFEST** : fichier PARTIEL `vintage: ancien`, `release: 2026-10-16`, `provenance: transcription`, note « ne remplace pas le CSV téléchargé ». **(Lu, `sd/MANIFEST.jsonl` l.1)**

### C.2 Révision Eurostat ou erreur ?

**Conclusion agent (lecture seule)** : **révision Eurostat**, pas une erreur de relecture arbitraire.

- Le 18/11/2026, Eurostat écrit explicitement que l’agrégat énergie de **septembre 2026** est révisé de **18,9 % → 19,0 %** et contribution **1,71 → 1,72**, suite à la révision allemande « Natural gas through networks », en renvoyant au communiqué du **16/10/2026**. **(Lu, `2-18112026-ap.html` ~l.5674)**
- La transcription PARTIEL reflète le **vintage 16/10** (URL et release dans MANIFEST).
- Les CSV du **25/11** reflètent le **vintage courant** après révision.

Cohérent avec `notes/citations_2026-11-25.json` et worksheet ADR-0024A déjà enregistrée.

### C.3 Correction proposée (non appliquée — option B ADR-0024)

**Si** tu choisis plus tard **option B** (ordre explicite) :

1. Mettre à jour la ligne `2026-09,energy` dans `sd/hicp_ea_2025-09_2026-09_PARTIEL.csv` : `19.0,1.72` (ou re-transcrire depuis le tableau révisé du 18/11).
2. Documenter dans MANIFEST une nouvelle entrée ou note de vintage (ne pas effacer l’historique sans décision).
3. Exécuter `python3 scripts/pilot_hicp_reverify_deposited_sd.py` → attendu `transcription_gaps: []`.
4. Rebuild pilote + empreintes écran si impact (humain).

**Tant que option A vaut** : ne pas corriger ; garder l’écart documenté.

---

## D. Fiche datée — `expires_on` 2026-12-17

### D.1 État lu (sans inventer de date)

| Champ | Valeur |
|-------|--------|
| Fichier produit (git) | `docs/produit/dated_parametre_ipch.json` |
| `expires_on` courant | **2026-12-17** (saisie humaine 2026-12-10) |
| `source` | Eurostat communiqué 2026-11-18 + CSV cités dans le JSON |
| Hint 2026-12-16 | `days_until_expires_on: 1`, `severity: alert` (`pilot_vague1_dated_expiry_hint.py`) **(Lu)** |

### D.2 Procédure du 17/12/2026 (et après échéance)

**Aucune nouvelle date ne doit être inventée.** La prochaine `expires_on` doit être **lue** sur la source Eurostat **après** publication (communiqué ou métadonnée primaire que tu auras choisie comme référence — alignée avec `source` du JSON).

| Étape | Action | Qui |
|-------|--------|-----|
| 1 | Consulter la **source primaire** (ligne `source` du JSON + communiqués / jeux postérieurs au 17/12 si publiés). | Humain |
| 2 | Si la source indique une **nouvelle date de fin de validité** ou un prolongement explicite → saisir `expires_on`, `recorded_at` (UTC), ajuster `source` si besoin dans `dated_parametre_ipch.json`. | Humain (ordre explicite pour écriture) |
| 3 | Si **aucune** prolongation documentée à l’échéance → traiter `past_due` : décision produit (retrait, renouvellement après lecture, gel). | Humain |
| 4 | Vérifier : `pilot_dated_parametre_status.py`, `pilot_e15_post_dated_verify.sh`, `pilot_vague1_dated_expiry_hint.py`. | Humain / CLI |
| 5 | Si JSON ou preuves datées changent → rebuild pilote, écran déposé, `SCREEN_DIGESTS` si empreintes bougent (`vague1-dated-expiry-operateur.md`). | Humain |
| 6 | **Ensuite** (ordre produit usuel) : poursuivre revues vague 1 (#1, …) — la datée est **hors** journal des six `under_review`. | Humain |

**Publication Eurostat attendue** : le prochain communiqué mensuel (décembre 2026 ou suivant) peut contenir la référence pour une nouvelle échéance — **à lire sur la page**, pas déduite par l’agent.

---

## E. Décisions restant **humaines** (liste)

1. **Fiche #1** : valider ou infirmer les cases S5.2 ; cocher la worksheet corpus ; **`append vague1 #1 --write`** si `complements` (ou `rejeter`) assumé.
2. **Fiche #6** : même schéma (ordre file : après #1–#5 selon priorité produit).
3. **SD énergie** : maintenir **ADR-0024 option A** (écarts acceptés) **ou** ordoncer **option B** et appliquer la correction PARTIEL (§C.3).
4. **Datée 2026-12-17** : lire Eurostat le jour J ou après ; **écrire** nouvelle `expires_on` seulement depuis source ; pas d’action agent sur le JSON sans ordre.
5. **Fiches #2–#5** : revues non couvertes en détail dans ce document (dry-runs déjà OK).
6. **Journal E-15 0/6** : optionnel, distinct des revues métier.
7. **Validation finale** : aucune fiche ne passe `validated` sans parcours humain complet (invariant pilote).

---

## F. Références rapides

| Sujet | Fichier |
|-------|---------|
| Écran revue | `$CORPUS/notes/revue_file_empreintes_stables_2026-11-25.html` |
| Worksheet #1 (non signée) | `$CORPUS/notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json` |
| ADR-0024 worksheet | `$CORPUS/notes/adr_0024_worksheet.json` |
| Guides | `docs/produit/vague1-revue-regles.md`, `pilot-checklist-s52-fr.md`, `vague1-dated-expiry-operateur.md` |

*Document généré par l’agent en mode lecture seule ; les avis « conforme / à vérifier » ne remplacent pas la signature S5.2.*