# Réponse opérateur — PARTIEL, datée, fiches #1 / #6 (lecture seule)

**2026-12-16** — aucune écriture corpus ; complète la synthèse du 2026-12-16.

---

## 1. Nature de `sd/hicp_ea_2025-09_2026-09_PARTIEL.csv`

**Ce n’est pas un téléchargement brut Eurostat.**

| Indice | Valeur (Lu) |
|--------|-------------|
| Fichier | `sd/hicp_ea_2025-09_2026-09_PARTIEL.csv` |
| MANIFEST | `provenance: transcription`, `vintage: ancien`, `release: 2026-10-16`, URL communiqué **16/10/2026** |
| Note MANIFEST | « transcription 2026-11-23 ; **ne remplace pas** le CSV téléchargé » |
| Téléchargements courants | `prc_hicp_minr__eurostat__2026-11-25.csv`, `prc_hicp_ctr__eurostat__2026-11-25.csv` (`provenance: telechargement`, `vintage: courant`) |

**Conclusion** : saisie / transcription manuelle partielle (7 mois), figée sur le vintage **16/10**, distincte des CSV API du **25/11**.

### Dry-run option B (simulation hors corpus, non appliquée)

Ligne concernée **avant** :

```text
2026-09,energy,18.9,1.71
```

**Après** (alignement communiqué **18/11/2026** + CSV 25/11) :

```text
2026-09,energy,19.0,1.72
```

`transcription_gaps` :

| État | Résultat |
|------|----------|
| Avant | 2 écarts (taux 18,9 vs 19,0 ; contribution 1,71 vs 1,72) |
| Après (simulation dans répertoire temporaire) | `[]` |

**Si tu ordonnes option B** : appliquer cette seule modification sur la ligne `2026-09,energy` du PARTIEL, mettre à jour MANIFEST / note de vintage, puis `python3 scripts/pilot_hicp_reverify_deposited_sd.py` sur le corpus réel.

---

## 2. Option A — texte de justification (proposition, hors corpus)

À enregistrer en note humaine si tu le souhaites (pas écrit par l’agent) :

> Les valeurs **énergie septembre 2026** de la transcription partielle (`hicp_ea_…_PARTIEL.csv`) reflètent le communiqué Eurostat du **16/10/2026** (taux annuel **18,9 %**, contribution **1,71** pp). Le communiqué du **18/11/2026** révise ces agrégats à **19,0 %** et **1,72** pp (révision Allemagne « Natural gas through networks »), confirmé par les CSV Eurostat téléchargés le **25/11/2025**. L’écart est d’environ **±0,1** point sur chaque champ ; ce n’est pas une erreur de saisie arbitraire mais un **décalage de vintage** entre transcription (16/10) et jeux courants (25/11). Pour le pilote, nous **acceptons** la transcription PARTIEL sans modifier les CSV ni le PARTIEL (ADR-0024 option A). Le contrôle différentiel épinglé reste inchangé au reverify.

(Cohérent avec `notes/adr_0024_worksheet.json` existante.)

---

## 3. Fiche datée — sens de `expires_on` et procédure 17/12/2026

**Convention produit** (documentée) : `expires_on` = date de la **prochaine publication complète Eurostat** attendue pour **rafraîchir** le paramètre daté — **pas** une « date de validité » publiée telle quelle par Eurostat sur la série.

Source interne : `docs/produit/dated_parametre_ipch.en_attente.md` — `2026-12-17 (convention : prochaine publication complète — pas une date Eurostat)`.

**Procédure le jour de publication (ou dès CSV + communiqué disponibles)** — **sans** traiter le paramètre en `past_due` comme stratégie par défaut :

1. Télécharger / déposer le **nouveau communiqué** et les **CSV** Eurostat (taux, contributions, poids si nécessaire) avec métadonnées `retrieved_on`, hashes.
2. **Refaire la fiche datée** : relecture KC-06, jeux SDMX / preuves, cohérence avec la série janv. 2025 – sept. 2026.
3. Mettre à jour `docs/produit/dated_parametre_ipch.json` :
   - `expires_on` → **prochaine** date de publication complète **lue** sur le calendrier / communiqué (pas inventée) ;
   - `source` et `recorded_at` (UTC) à jour.
4. `pilot_dated_parametre_status.py`, `pilot_e15_post_dated_verify.sh` ; rebuild pilote ; empreintes écran si changement.
5. Optionnel : reverify SD ; si tu changes le PARTIEL (option B), refaire ADR / gaps.

---

## 4–5. Fiches #1 et #6

Voir tableaux détaillés dans [`pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md`](pilot-revue-synthese-fiches1-6-sd-dated-dec2026.md) §A et §B (inchangés, lecture seule).

---

## Décisions humaines restantes

1. **SD** : maintenir option A ou ordonner option B (appliquer ligne PARTIEL 19,0 / 1,72).
2. **17/12+** : cycle publication → JSON datée + dépôt corpus (pas `past_due` par défaut).
3. **#1** : signer checklist corpus ; `append vague1 #1 --write` quand prêt.
4. **#6** puis autres fiches — checklists + append.
5. Coller tes listes « champs assumés / false + raison » pour figer la checklist brouillon ci-dessous.