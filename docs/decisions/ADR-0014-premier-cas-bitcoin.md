# ADR-0014 — Premier cas Bitcoin à 24 heures

## Statut
Remplacé par ADR-0017 le 18 novembre 2026. Conservé (objet publié).

## Contexte
V-GV-08 / ADR-0014 : valeur, intervalle ou probabilité. V-GV-09 : source observée. Bloque S8.4.

L’exemple M4 11.4 (médiane 0, intervalle ±0,03) est **illustratif et fictif**. Il n’est pas une donnée.

## Décision
- **Variable** : rendement logarithmique sur 24 h, unité `1`.
- **Kind** : `valeur` (pas `intervalle` : aucune largeur sourcée ; ±0,03 non repris).
- **Baseline** : naïve / marche aléatoire, log-rendement `0`.
- **Méthode de prévision** : la même naïve (F12.1), pas un modèle de marché.
- **Source** : instantané **local** `fixture_macro` / `BTCUSD.TEST`, unité `USD`. Pas d’HTTP. Les prix du jeu de test ne sont pas un cours Bitcoin.

## Conséquences
- Un intervalle ou une source de marché exige une nouvelle ADR et un instantané réel.
- F6 (crypto) n’est pas appelé : pas de S2F ni d’heuristique de prix.
