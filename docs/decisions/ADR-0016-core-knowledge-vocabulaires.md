# ADR-0016 — Vocabulaires du Core Knowledge (module 3)

## Statut
Décidé le 17 novembre 2026 par le porteur du projet. Reprend les propositions du module 3 (13 types, 2 axes, 6 statuts, 4 niveaux, grades 1 à 4). Langue : ADR-0007. Rôles : ADR-0005.

## Contexte
Le module 3 exige, avant le schéma SQL, des vocabulaires fermés. D1–D8 étaient déjà décidés. D9–D13 et P-KN-01 à P-KN-04 sont ici figés.

Le préfixe `ck.` existe dans `ids.py`. L’enveloppe AQE accepte `knowledge_ref.key` à ce format.

## Décision

### Déjà décidé (rappel)
- Connaissances structurées ici ; études et preuves dans la Library (D1).
- Quatre natures, distinctes du niveau Play et de la confiance AQE (D2).
- Play vs connaissance générale : deux catégories ; K12 jamais générale en V1 (D3).
- Un agent propose ; un humain valide (D5, ADR-0005).
- Sept critères de validation (D6).
- Un rapport n’est pas promu automatiquement (D7).
- Une validation automatique n’est pas une revue humaine (D8).
- Projet Supabase dédié (ADR-0001). Pas de `vector(1024)` tant que V-LB-02 n’est pas confirmé.
- Données de joueurs : pas d’envoi externe ; K12 agrégé.

### « Validated »
**« Validated » signifie : la fiche a passé la validation de son niveau, dans son périmètre.** Cela ne signifie pas « vrai partout ». La date de dernière vérification dit quand elle a été examinée, pas qu’elle est toujours exacte.

### Vague 1
Les **13 types existent dans le schéma**. On n’implémente d’abord que ceux du premier rapport : `definition`, `methode`, `formule`, `limite`, `parametre_date`, `regle_operationnelle` (K01, K03, K04, K05, K08, K09). Les autres types sont refusés à la création (`OUT_OF_DOMAIN`) jusqu’à une vague suivante, sauf le contrôle T-KN-02 (K06 sans portée).

### Vocabulaires

| Code | `item_type` | Niveau par défaut |
|---|---|---|
| K01 | `definition` | leger |
| K02 | `relation_theorique` | standard |
| K03 | `methode` | standard |
| K04 | `formule` | standard |
| K05 | `limite` | standard |
| K06 | `resultat_empirique` | fort |
| K07 | `synthese` | fort |
| K08 | `parametre_date` | critique |
| K09 | `regle_operationnelle` | critique |
| K10 | `composant` | standard |
| K11 | `sectoriel` | standard à fort |
| K12 | `comportemental_asset_play` | fort |
| K13 | `hypothese` | revue avant citation |

Deux axes :

| Axe | Champ | Valeurs |
|---|---|---|
| Nature | `nature` | `observation`, `hypothese`, `resultat`, `connaissance_reutilisable` |
| Cycle de vie | `status` | `candidate`, `under_review`, `validated`, `contested`, `deprecated`, `rejected` |

`rejected` : candidate refusée, conservée.

Compatibilité : K01–K05 et K08–K10 → `connaissance_reutilisable` ; K06 → `observation` ou `resultat` ; K07 et K11 → `resultat` ou `connaissance_reutilisable` ; K12 → `observation` ; K13 → `hypothese` (jamais `validated` comme un fait).

Niveaux : `leger`, `standard`, `fort`, `critique`. Grades 1 à 4, **sans pourcentage**.

Clés : anglais, minuscules, sans accent (`ck.demand.price_elasticity`), immuables (ADR-0007). `item_id` = `canonical_key`.

Seul un enregistrement de revue pose `validated` (KC-17). Colonne `reviewer` dès le schéma (ADR-0005).

### Hors de cette ADR
- Interface de revue : écran HTML minimal (ADR-0012).
- Fréquences de revalidation (V-KN-04).
- Documentation des méthodes CK vs AQE (V-KN-05) ; exécution AQE si fiche non Validated (V-KN-06).
- Thème du premier rapport (V-KN-07, V-LB-11).
- Sortie des K12 hors AKB (V-KN-08).
- Format d’import du catalogue AQE (V-KN-10).

## Conséquences
- S5.1 (tables `ck_*`, clés, alias) peut commencer.
- Import AQE : Candidate seulement, plus tard.
- Pas de colonne vectorielle.
