# ADR-0017 — Bitcoin 24 h : une variable de base, les autres dérivées

## Statut
Décidé le 18 novembre 2026. Remplace ADR-0014.

## Contexte
ADR-0014 avait tranché une `valeur` (log-rendement, naïve 0) faute de largeur sourcée. La recommandation reprise ici : ne pas choisir parmi quatre kinds ; une seule variable, dont on déduit les trois autres. L’exemple M4 ±0,03 reste fictif et n’est pas une donnée.

## Décision
- **Variable de base** : rendement logarithmique 24 h, `r = ln(P_{t+24h} / P_t)` via `f1.returns.log`.
- **Kind enregistré** : `intervalle`. Quantiles Hyndman-Fan type 7 aux niveaux 10 %, 50 %, 90 %, calculés sur la distribution historique récente du jeu de test. Pas de ±0,03.
- **Heure** : instantané quotidien à **10:00:00Z**. Pas de « clôture » (marché 24 h).
- **Prix de référence (réel)** : indice agrégé, jamais une seule place peu liquide. **Non branché.** Le développement utilise une fixture étiquetée.
- **Baseline** : médiane naïve 0, largeur = mêmes quantiles historiques.
- **Dérivés (pas des prévisions séparées)** :
  - cours à T+24 h : `f1.returns.end_from_log` sur la médiane ;
  - P(hausse) : `f10.describe.share_positive` sur le même échantillon ;
  - signal hausse / baisse / inchangé : médiane > 0, < 0, = 0.
- **Sources** :
  - tests : `fixture_btc24h`, `is_test=true`, graine 20261118, série `BTCUSD.TEST` ;
  - hors test : fixture refusée ;
  - prévision réelle : API de prix Asset Play si V-03 / V-04 et licence, horodatage, historique, indice agrégé tiennent ; sinon autre source après lecture des conditions. Asset IA ne fait pas d’HTTP : un collecteur écrit l’instantané.
- Prix manquant à l’échéance : `INSUFFICIENT_DATA`, pas de comblement.

## Conséquences
- Une prévision par jour : fenêtres non chevauchantes. Pas de conclusion de couverture avant un volume documenté ailleurs.
- F6 / S2F non appelés.
- V-GV-09 (source de marché réelle) reste ouvert.
