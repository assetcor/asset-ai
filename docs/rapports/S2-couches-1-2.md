# Rapport — S2.3 à S2.8 (couches 1 et 2 AQE)

Résumé : le socle de calcul interne (statistique, séries, simulation, risque, certificats, routage déterministe, méthodes pivots) est exécutable sans API. Les seuils « à sourcer » restent des entrées ; aucun chiffre réglementaire n'est codé en dur.

## Fichiers créés ou modifiés

- `src/asset_ia/aqe/f10/describe.py`, `ols.py`
- `src/asset_ia/aqe/f11/unitroot.py`, `diagnostics.py`, `stationarity.py`
- `src/asset_ia/aqe/f12/montecarlo.py`
- `src/asset_ia/aqe/f19/` (VaR/ES, backtests, confidence_status)
- `src/asset_ia/aqe/f20/solve.py`
- `src/asset_ia/aqe/f2/`, `f3/`, `f5/`, `f9/`, `f14/`
- `src/asset_ia/aqe/methods/f2.py`, `f3.py`, `f5.py`, `f9.py`, `f10.py`, `f12.py`, `f14.py`, `f19.py`, `f20.py`
- `src/asset_ia/aqe/pipeline.py`, `engine.py`, `registry.py`
- `tests/test_f10.py`, `test_f11.py`, `test_f12.py`, `test_f19.py`, `test_f20.py`, `test_pivots.py`, `test_pipeline.py`

## Tests ajoutés

ADF/KPSS avec seuil sourcé, pipeline vintage+fréquence, Monte Carlo vs 1/2, antithétiques exacts, n=(z·σ/ε)², ES principale, VaR non additionnée, Kupiec, confidence_status à composantes, racine certifiée, IIS de bornes, CAPM, Sharpe, duration, DCF, agrégats/ratios/Dupont, Laspeyres/Fisher, routage `risque_queue` et `indice_prix`.

Résultats : 126 tests, tous passés (`pytest -q`).

## Critères d'acceptation

| Étape | Critère | Statut |
|---|---|---|
| S2.3 | Aucun comblement silencieux | Tenue (`refuse` / `drop`) |
| S2.3 | Lecture ADF+KPSS 2×2 | Tenue |
| S2.3 | Reproductibilité par graine | Tenue (F10.11 enregistre ; MC rejoue) |
| S2.4 | Comparaison à une formule fermée | Tenue (E[U]=1/2 ; antithétiques exacts) |
| S2.4 | Reproductibilité | Tenue |
| S2.4 | Nombre de chemins pour une précision cible | Tenue, z et ε fournis |
| S2.5 | ES mesure principale | Tenue |
| S2.5 | VaR jamais additionnée | Tenue (refus typé) |
| S2.5 | Chaque refus porte un code typé | Tenue |
| S2.6 | Infaisable → contraintes en conflit | Tenue |
| S2.6 | Résultat vérifié hors solveur | Tenue |
| S2.7 | Précondition bloquante → écartée avec raison | Tenue |
| S2.7 | Routeur sans modèle de langage | Tenue |
| S2.8 | Cas manuels reproduits | Tenue |
| S2.8 | Part de VT : alerte seulement si seuil fourni | Tenue |
| S2.8 | Enveloppe complète | Tenue |

## Pièges traités

- F10-P02, F10-P03, F10-P04 (pas de look-ahead : pas de stats roulantes ici)
- F11-P01 vintage, F11-P03 jointure ADF+KPSS, F11-P05 spécification obligatoire
- F12-P17 validation contre formule fermée, F12-P19 n calculé, F12-P21 graine
- F19-P02 VaR non additionnée, F19-P11 Kupiec n'est pas le seul backtest (Christoffersen présent)
- F20-P01 statut + certificat
- F3.2 g < r ; seuil de part de VT non inventé
- F9 annualisation obligatoire pour Sharpe

## Écarts avec la spécification

- Générateur PCG64 non branché : `sha256_counter` étiqueté.
- Saisonnalité et ruptures du pipeline F11.14 : `not_run` (F11.1 / F11.8 non écrits).
- Solveurs LP/QP/MILP : classifiés, non branchés.
- Tables MacKinnon / χ² / Bâle : pas de constantes internes ; `critical_value` exigé.
- Diagnostics OLS : R² ajusté, VIF, Durbin-Watson ; pas RESET/White/Cook.
- Courbe F5.3 (Nelson-Siegel, bootstrap) non écrite ; coupon annuel seulement.
- DCF : flux fournis, pas de fade ni multiple de sortie.

## Points à vérifier restants

- V-AR-03 : seuils réglementaires et part de VT à sourcer.
- V-12 : convention Hyndman-Fan du rapport Asset Play (déjà obligatoire ici, type non figé globalement).
- ADR-0003 : langage du service AQE (Python en place, décision non tranchée).

## Questions

1. Faut-il figer un type Hyndman-Fan unique (7) dans le registre, ou continuer à l'exiger à chaque appel ?
2. Où sourcer les seuils MacKinnon, KPSS et χ² (Kupiec, Ljung-Box) pour les enregistrer comme paramètres datés (S6.3) ?
3. Le chemin du dépôt Asset Play est-il disponible pour S3.1, ou on reste sur la logique AQE / AKB hors Play ?

## Décisions à documenter (ADR)

Aucune tranchée ici. V-AR-03 et ADR-0003 restent ouverts.
