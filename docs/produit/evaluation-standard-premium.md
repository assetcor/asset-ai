# Protocole Standard / Premium — S10.4 / Guide 7.5

Catalogue machine : `contracts/premium_protocol_7_5.v1.json`.

Les gains « 0 à 25 % » du Premium sont une **hypothèse de conception**, pas une mesure.

## Cinq types (mêmes sources, mêmes données de départ, deux modes)

1. Analyse financière d’entreprise  
2. Étude sectorielle  
3. Analyse macroéconomique  
4. Confrontation d’études contradictoires  
5. Étude prospective à scénarios  

Comparer uniquement à **même horizon / même période** (GV-42 analogiquement : pas de modes sur des dossiers différents).

## Grille (100 %)

| Critère | Poids |
|---|---|
| Exactitude factuelle et qualité des sources | 30 % |
| Profondeur du raisonnement | 25 % |
| Qualité des hypothèses et contre-arguments | 15 % |
| Exactitude des calculs | 15 % |
| Clarté du rapport final | 15 % |

Coût réel à compter : tous les appels de modèles, préparation documentaire, OCR, reprises. Puis coût par tâche **réussie**.

## État actuel

`run_protocol` cadre les 10 cellules (5 × 2). Statut `no_model`, coût `0` (plafond ADR-0004). **Pas de notes. Pas de conclusion.** `conclude()` → `INSUFFICIENT_DATA`.
