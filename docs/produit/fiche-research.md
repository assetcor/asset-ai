# Fiche produit — Premier rapport Research

Statut : **tranché** (ADR-0020, amendé 22 novembre 2026). Famille B, pilote interne, pas un produit vendu. A-08 : résultats seulement, **aucune recommandation d’investissement**.

Première offre déjà tranchée : Research (réponse 14). Langues : français et anglais (réponse 19 / 37).

## Familles proposées (en choisir une)

| Code | Famille | Question type | Public type |
|---|---|---|---|
| A | Veille sectorielle | Que s’est-il passé d’établi, sur une période, dans un secteur nommé ? | Professionnel qui suit un secteur, pas un conseil d’achat |
| B | Macroéconomie | Quelle lecture datée d’un agrégat ou d’un régime, avec sources T1 et limites ? | Lecteur qui veut un état des lieux, pas une prévision d’action |
| C | Analyse d’entreprise | Que dit le dossier (comptes, structure) à une date, sans prix-cible ? | Analyste interne ; pas une note sell-side |
| D | Rapport thématique | Quelle synthèse d’un mécanisme (définition + preuves), bornée par les fiches `validated` ? | Lecteur Research ; Candidate exclue comme fait |

## Champs (ADR-0020)

- Famille : **B**
- Question : contributions **énergie**, **alimentation-alcool-tabac**, **biens industriels hors énergie**, **services** à l’IPCH zone euro, janv. 2025–sept. 2026 — voir `docs/produit/theme.json`
- Périmètre : EA20 jusqu’en déc. 2025, EA21 depuis janv. 2026 ; taux annuel + contributions en points
- Classification : même version 2025/2026 ; rupture métadonnées signalée
- Coupure : septembre 2026 ; octobre flash exclu ou provisoire
- « Biens hors énergie » : AAT + BINE, avec détail ; ≠ IPCH hors énergie (qui inclut services)
- Public : lecteur interne / analyste macro ; pas le grand public cherchant un conseil
- Forme : note courte ponctuelle
- Client : aucun, pilote
- A-08 : analyse économique générale, aucune recommandation sur un instrument, aucune personnalisation
- Registre : descriptif ; aucune causalité

## Contraintes déjà posées

- Citations avec statut, version, portée.
- Chiffres uniquement depuis des enveloppes AQE.
- Contrôle différentiel AQE vs contributions publiées (écart = arrondi).
- Fiches critiques `validated` : aucune tant que la revue humaine n’a pas eu lieu (V-KN-07).
- Données : dépôt manuel Source Data + corpus Library ; **aucun HTTP** ; labels `source` / `retrieved_on` / `content_hash` obligatoires.
- Liste dépôt : `docs/produit/corpus-manquant.md`.

## Décision

ADR-0020 (amendé 22 nov. 2026).
