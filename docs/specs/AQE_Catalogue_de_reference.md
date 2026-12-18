# AQE Catalogue de référence (FR)

Extrait texte du document Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`. Seuils « à sourcer » = V-AR-03, non inventés.

ASSET IA
AQE — Asset Quant Engine
Catalogue de référence : familles, méthodes, calculs, dépendances et pièges
Rubrique
Détail
Statut
Document de cadrage v0.1, avant implémentation dans Cursor
Date
26 octobre 2026
Périmètre
20 familles quantitatives, 228 sous-domaines, 58 moteurs N3 candidats
Pièges documentés
497 pièges par famille (dont 59 critiques) et 95 pièges transversaux
Méthode
Synthèse de la littérature de référence ; vérification en ligne, le 26 octobre 2026, des paramètres réglementaires les plus mouvants (Bâle III / FRTB, seuils HHI)
Avertissement
Les constantes, seuils et dates marqués « à sourcer » doivent être vérifiés à la source primaire au moment de rédiger chaque fiche. Aucun résultat de ce catalogue ne constitue une recommandation d’investissement.
Table des matières
Word propose de mettre à jour les champs à l’ouverture : répondre « Oui » pour recalculer les numéros de page. La section A.9 « Navigation rapide » offre des liens cliquables vers chaque famille.

Partie A — Cadre, principes et règles de routage	5
A.1 Définition et périmètre	5
A.2 Légende et conventions de lecture	6
A.3 Fiche standard d’une entrée du catalogue	6
A.4 Règles de sélection : le pipeline de routage	7
A.5 Enveloppe de résultat commune	7
A.6 Codes de refus typés	7
A.7 Principes transversaux à figer tôt	7
A.8 Règles d’or AQE	8
A.9 Navigation rapide	8
Partie B — Catalogue par famille	9
Famille 1 — Mathématiques financières	11
F1 · Carte d’identité	11
F1 · Sous-domaines, outils et méthodes	11
F1 · Pièges et usages à éviter	13
F1 · Hypothèses testables et contrôles	14
F1 · Moteurs N3 candidats	14
F1 · Règles d’attribution et notes	14
Famille 2 — Comptabilité et analyse financière	15
F2 · Carte d’identité	15
F2 · Sous-domaines, outils et méthodes	15
F2 · Pièges et usages à éviter	17
F2 · Hypothèses testables et contrôles	18
F2 · Moteurs N3 candidats	18
F2 · Règles d’attribution et notes	18
Famille 3 — Valorisation des entreprises	19
F3 · Carte d’identité	19
F3 · Sous-domaines, outils et méthodes	19
F3 · Pièges et usages à éviter	21
F3 · Hypothèses testables et contrôles	23
F3 · Moteurs N3 candidats	23
F3 · Règles d’attribution et notes	23
Famille 4 — Actions et marchés boursiers	24
F4 · Carte d’identité	24
F4 · Sous-domaines, outils et méthodes	24
F4 · Pièges et usages à éviter	26
F4 · Hypothèses testables et contrôles	27
F4 · Moteurs N3 candidats	27
F4 · Règles d’attribution et notes	27
Famille 5 — Obligations et crédit	29
F5 · Carte d’identité	29
F5 · Sous-domaines, outils et méthodes	29
F5 · Pièges et usages à éviter	31
F5 · Hypothèses testables et contrôles	32
F5 · Moteurs N3 candidats	32
F5 · Règles d’attribution et notes	32
Famille 6 — Cryptomonnaies et actifs numériques	33
F6 · Carte d’identité	33
F6 · Sous-domaines, outils et méthodes	33
F6 · Pièges et usages à éviter	35
F6 · Hypothèses testables et contrôles	36
F6 · Moteurs N3 candidats	36
F6 · Règles d’attribution et notes	36
Famille 7 — Matières premières	37
F7 · Carte d’identité	37
F7 · Sous-domaines, outils et méthodes	37
F7 · Pièges et usages à éviter	39
F7 · Hypothèses testables et contrôles	40
F7 · Moteurs N3 candidats	40
F7 · Règles d’attribution et notes	40
Famille 8 — Devises et Forex	41
F8 · Carte d’identité	41
F8 · Sous-domaines, outils et méthodes	41
F8 · Pièges et usages à éviter	42
F8 · Hypothèses testables et contrôles	43
F8 · Moteurs N3 candidats	43
F8 · Règles d’attribution et notes	44
Famille 9 — Portefeuille et allocation d’actifs	45
F9 · Carte d’identité	45
F9 · Sous-domaines, outils et méthodes	45
F9 · Pièges et usages à éviter	47
F9 · Hypothèses testables et contrôles	48
F9 · Moteurs N3 candidats	49
F9 · Règles d’attribution et notes	49
Famille 10 — Statistiques et probabilités	50
F10 · Carte d’identité	50
F10 · Sous-domaines, outils et méthodes	50
F10 · Pièges et usages à éviter	53
F10 · Hypothèses testables et contrôles	54
F10 · Moteurs N3 candidats	54
F10 · Règles d’attribution et notes	55
Famille 11 — Économétrie et séries temporelles	56
F11 · Carte d’identité	56
F11 · Sous-domaines, outils et méthodes	56
F11 · Pièges et usages à éviter	59
F11 · Hypothèses testables et contrôles	60
F11 · Moteurs N3 candidats	60
F11 · Règles d’attribution et notes	60
Famille 12 — Prévision et simulation	61
F12 · Carte d’identité	61
F12 · Sous-domaines, outils et méthodes	61
F12 · Pièges et usages à éviter	64
F12 · Hypothèses testables et contrôles	65
F12 · Moteurs N3 candidats	65
F12 · Règles d’attribution et notes	65
Famille 13 — Microéconomie quantitative	66
F13 · Carte d’identité	66
F13 · Sous-domaines, outils et méthodes	66
F13 · Pièges et usages à éviter	69
F13 · Hypothèses testables et contrôles	69
F13 · Moteurs N3 candidats	70
F13 · Règles d’attribution et notes	70
Famille 14 — Indices de prix et de quantités	71
F14 · Carte d’identité	71
F14 · Sous-domaines, outils et méthodes	71
F14 · Pièges et usages à éviter	73
F14 · Hypothèses testables et contrôles	74
F14 · Moteurs N3 candidats	74
F14 · Règles d’attribution et notes	74
Famille 15 — Macroéconomie quantitative	75
F15 · Carte d’identité	75
F15 · Sous-domaines, outils et méthodes	75
F15 · Pièges et usages à éviter	77
F15 · Hypothèses testables et contrôles	78
F15 · Moteurs N3 candidats	78
F15 · Règles d’attribution et notes	78
Famille 16 — Monnaie et système bancaire	80
F16 · Carte d’identité	80
F16 · Sous-domaines, outils et méthodes	80
F16 · Pièges et usages à éviter	82
F16 · Hypothèses testables et contrôles	83
F16 · Moteurs N3 candidats	83
F16 · Règles d’attribution et notes	83
Famille 17 — Politiques économiques et monétaires	84
F17 · Carte d’identité	84
F17 · Sous-domaines, outils et méthodes	84
F17 · Pièges et usages à éviter	86
F17 · Hypothèses testables et contrôles	87
F17 · Moteurs N3 candidats	87
F17 · Règles d’attribution et notes	87
Famille 18 — Commerce international	88
F18 · Carte d’identité	88
F18 · Sous-domaines, outils et méthodes	88
F18 · Pièges et usages à éviter	91
F18 · Hypothèses testables et contrôles	91
F18 · Moteurs N3 candidats	92
F18 · Règles d’attribution et notes	92
Famille 19 — Risque et robustesse	93
F19 · Carte d’identité	93
F19 · Sous-domaines, outils et méthodes	93
F19 · Pièges et usages à éviter	96
F19 · Hypothèses testables et contrôles	97
F19 · Moteurs N3 candidats	98
F19 · Règles d’attribution et notes	98
Famille 20 — Optimisation et recherche opérationnelle	99
F20 · Carte d’identité	99
F20 · Sous-domaines, outils et méthodes	99
F20 · Pièges et usages à éviter	102
F20 · Hypothèses testables et contrôles	103
F20 · Moteurs N3 candidats	103
F20 · Règles d’attribution et notes	103
Partie C — Dépendances et propriété des outils	104
C.1 Règle de propriété	104
C.2 Registre des attributions décidées	104
C.3 Tableaux de dépendances d’origine	105
C.4 Carte des dépendances par famille	107
C.5 Registre des propriétaires par famille	108
C.6 Outils les plus partagés et ordre d’implémentation	111
C.7 Boucles et points d’attention du graphe	111
Partie D — Catalogue des moteurs N3	113
Partie E — Registre des hypothèses testables	116
Partie F — Registre transversal des pièges et erreurs potentielles	120
F.1 Données et temps	120
F.2 Conventions et définitions	120
F.3 Statistique et économétrie	121
F.4 Modèles financiers et économiques	122
F.5 Numérique et implémentation	122
F.6 Agents, LLM et gouvernance	123
F.7 Réglementaire et juridiction	124
F.8 Index des pièges critiques par famille	124
Partie G — Registre des constantes, seuils et paramètres	127
Partie H — Formulaire des calculs clés	130
Partie I — Audit de cohérence et points ouverts	134
I.2 Périmètres à valider	135
Partie J — Plan d’implémentation	136
J.1 Couches	136
J.2 Définition de « terminé » pour une fiche	136
J.3 Prochaines étapes	136
Annexes	137
Annexe 1 — Acronymes	137
Annexe 2 — Références de cadrage par famille	138

Partie A — Cadre, principes et règles de routage
A.1 Définition et périmètre
AQE est le moteur quantitatif d’Asset IA. Son objectif est de calculer, tester et évaluer des hypothèses économiques et financières à l’aide de formules mathématiques, de méthodes spécialisées et de moteurs d’analyse.
Les trois niveaux
Niveau
Nom
Définition
Exemples
N1
Outils quantitatifs
Formules et calculs élémentaires réutilisables
Rendements, ratios, élasticités, indices de Laspeyres et de Paasche, régressions, actualisation
N2
Méthodes financières et économiques
Ensembles cohérents d’outils répondant à une question précise
Méthode Buffett, DCF, calcul de duration, estimation d’une élasticité
N3
Moteurs d’analyse
Systèmes qui sélectionnent et combinent plusieurs méthodes pour un problème complexe
Évaluer une entreprise, analyser l’inflation, mesurer le risque d’un portefeuille
Objectifs de développement
	•	Conserver les vingt familles comme périmètre de référence, sans en ajouter pour le moment, et les enrichir progressivement.
	•	Pour chaque famille : sous-domaines, formules, méthodes, hypothèses testables, données nécessaires, dépendances entre calculs.
	•	Définir précisément quelle formule ou méthode utiliser, dans quelles circonstances, avec quelles données, pour répondre à quelle question, et dans quels cas ne pas l’utiliser.
	•	Doter chaque méthode de contrôles, de limites documentées et, si nécessaire, de méthodes alternatives.
	•	Construire un moteur modulaire, extensible et vérifiable : les calculs s’exécutent dans le backend, jamais inventés par un modèle de langage.
	•	Fournir des résultats structurés et traçables que les agents d’Asset IA exploitent pour investigations, analyses et validations.
	•	Priorité actuelle : définir le catalogue et les règles de sélection avant l’implémentation complète dans Cursor.
Les vingt familles
N°
Famille
Rôle
Moteurs N3
F1
Mathématiques financières
Socle de calcul appelé par toutes les autres familles : valeur temps, taux, rendements, pricing par arbitrage, solveurs de racines.
0
F2
Comptabilité et analyse financière
Normaliser les états financiers, calculer agrégats et ratios, diagnostiquer rentabilité, liquidité, structure, qualité des résultats et risque de défaillance.
2
F3
Valorisation des entreprises
Estimer la valeur d’une entreprise ou d’un titre par plusieurs méthodes (flux, multiples, patrimoine, investisseur, non coté, M&A) et exposer l’écart entre méthodes.
1
F4
Actions et marchés boursiers
Rendement, risque, facteurs, signaux, microstructure, indices, options (usages), événements, positionnement, ETF.
1
F5
Obligations et crédit
Pricing et sensibilité des obligations, courbes, modèles de taux, spreads, modèles de défaut et de perte, analyse d’émetteur, marchés monétaires, portefeuilles obligataires.
3
F6
Cryptomonnaies et actifs numériques
Taxonomie, données, tokenomics, valorisation on-chain et de protocoles, DeFi (AMM, prêt, perpétuels), dérivés crypto, risque spécifique, indicateurs, fiscalité.
2
F7
Matières premières
Contrats, courbe à terme et portage, modèles de prix, fondamentaux offre-demande, métaux, énergie, agricole, couverture, positionnement.
2
F8
Devises et Forex
Conventions de cotation, forwards et basis, valeur d’équilibre, rendement et risque, stratégies, options FX, couverture, macro et crises de change, microstructure.
2
F9
Portefeuille et allocation d’actifs
Mesure du portefeuille, estimation des intrants, théorie moderne et alternatives, allocation stratégique et tactique, performance et attribution, rebalancement, dépendance, dimensionnement, patrimoine global, actifs privés.
3
F10
Statistiques et probabilités
Données i.i.d.
3
F11
Économétrie et séries temporelles
Traite la dépendance temporelle.
3
F12
Prévision et simulation
F11 estime et diagnostique ; F12 produit des prévisions et trajectoires simulées, et les évalue.
4
F13
Microéconomie quantitative
Offre et demande, élasticités (cœur de la famille), consommateur, producteur, pouvoir de marché, jeux, information, économie publique, travail, prix et valeur client, microéconométrie.
3
F14
Indices de prix et de quantités
Le choix de la formule d’indice est tranché une seule fois ici et réutilisé par F1.8 (déflation), F2 (prix-volume), F8.3 (taux de change réel) et F15 (PIB, inflation).
3
F15
Macroéconomie quantitative
Structure et dynamique de l’économie : comptabilité nationale, croissance, cycle, inflation, travail, demande agrégée, modèles structurels, indicateurs, démographie, cycles financiers, bornes de plausibilité.
4
F16
Monnaie et système bancaire
Mécanique monétaire et bancaire : agrégats, crédit, bilan des banques, solidité et liquidité, stress tests, risque systémique.
4
F17
Politiques économiques et monétaires
Applique les outils de F15 et F16 à la décision de politique publique.
4
F18
Commerce international
Flux de biens, de services et de capitaux entre pays.
4
F19
Risque et robustesse
Deux blocs.
5
F20
Optimisation et recherche opérationnelle
Couche de résolution : formule, choisit le solveur, résout, certifie.
5
A.2 Légende et conventions de lecture
Terme
Signification
N1 / N2 / N3
Niveau de l’entrée du catalogue (outil, méthode, moteur).
Propriétaire
Famille qui définit l’outil une seule fois. Les autres familles l’appellent, elles ne le redéfinissent pas.
Gravité C (Critique)
Piège qui invalide le résultat ou le rend dangereux ; le moteur doit refuser ou alerter bloquant.
Gravité E (Élevée)
Piège qui biaise nettement le résultat ; alerte obligatoire dans warnings.
Gravité M (Moyenne)
Piège qui dégrade la précision ou la lisibilité ; mention dans limitations.
à sourcer
Valeur ou seuil à vérifier à la source primaire au moment de rédiger la fiche.
heuristique
Indicateur sans fondement causal ou prédictif établi ; ne peut jamais être présenté comme valorisation ou prévision.
exploratoire
Méthode récente ou non validée ; sortie étiquetée et non utilisée seule.
périmètre à valider
Notion dont l’appartenance au périmètre AQE reste à décider.
F x.y
Renvoi vers la sous-section y de la famille x.
A.3 Fiche standard d’une entrée du catalogue
Chaque outil (N1), méthode (N2) et moteur (N3) est décrit par la même fiche, lisible par un humain et exploitable par un agent.
Champ
Contenu
id / niveau / famille / sous-domaine
Identifiant stable, par exemple val.dcf.fcff.
Question à laquelle elle répond
Formulée en langage naturel ; sert au routage.
Entrées
Variables, types, unités, périodicité, devise, bornes valides.
Formule ou algorithme
Définition mathématique et conventions (base de jours, composition, etc.).
Hypothèses testables
Conditions de validité, avec le test associé quand il existe.
Quand l’utiliser
Contextes, types d’actifs ou de données adaptés.
Quand ne pas l’utiliser
Exclusions explicites (par exemple DCF pour une entreprise sans flux prévisibles).
Dépendances
Outils N1 ou méthodes N2 appelés, données amont.
Contrôles
Validation des entrées, cohérence des sorties, cas de test de référence.
Limites documentées
Biais connus, sensibilités, instabilités.
Alternatives
Méthodes de repli avec la condition de bascule.
Sortie
Résultat structuré selon l’enveloppe commune.
Statut
Spécifié, implémenté ou vérifié, avec version.
A.4 Règles de sélection : le pipeline de routage
Le choix d’une méthode suit un pipeline déterministe, et non le jugement libre du LLM.
Étape
Nom
Contenu
1
Qualification de la question
Le type de question est classé (valoriser, mesurer un risque, prévoir, comparer, tester une hypothèse…) et rattaché à une ou plusieurs familles.
2
Inventaire des données disponibles
Pour chaque méthode candidate, comparaison des entrées requises à l’existant (séries, états financiers, prix, fréquence, historique minimal).
3
Filtrage par préconditions
Une méthode est écartée si une hypothèse bloquante échoue (série non stationnaire, historique trop court…). Les tests viennent du registre de F10.4.
4
Classement des candidates
Pertinence pour la question, qualité des données, niveau de robustesse. Les alternatives sont conservées.
5
Exécution et contrôles
Calcul en backend, puis contrôles post-calcul.
6
Explicabilité
Le résultat indique pourquoi cette méthode a été choisie, pourquoi les autres ont été écartées, et ce qui manquerait pour en utiliser une meilleure.

Règle des moteurs N3
Un moteur N3 n’utilise jamais une seule méthode : il en combine plusieurs (par exemple DCF, multiples et méthode Buffett pour évaluer une entreprise) et expose les écarts entre elles.
A.5 Enveloppe de résultat commune
Tous les calculs renvoient la même structure, ce qui rend les résultats traçables pour les agents.
Champ
Contenu
Origine
result
Valeur(s) avec unité.
Socle
method_id, version
Identifiant de la méthode et version de la formule / convention.
Socle
inputs_used
Entrées utilisées et leur source (horodatage, vintage, devise).
Socle
assumptions
Hypothèses retenues, vérifiées ou non.
Socle
checks
Contrôles passés, échoués ou non applicables.
Socle
warnings, limitations
Alertes et limites documentées.
Socle
alternatives
Méthodes non retenues et raison.
Socle
trace
Sous-calculs intermédiaires.
Socle
robustness
Sensibilités dominantes, stabilité, accord inter-méthodes.
Ajout F19.11
confidence_status
Statut discret {élevé, moyen, faible, non calculable} publié avec ses composantes.
Ajout F19.11
A.6 Codes de refus typés
Code
Cas
Réponse attendue
INPUT_INVALID
Entrée hors type, unité, bornes ou format.
Corriger l’entrée.
PRECONDITION_FAILED
Une hypothèse bloquante échoue (stationnarité, g < r, convexité…).
Méthode alternative proposée.
INSUFFICIENT_DATA
Historique ou échantillon trop court.
Méthode à moindre exigence, ou intervalle élargi.
NON_CONVERGENCE
Solveur, YTM, vol implicite, MCMC non convergés.
Autre solveur, bornes, multi-start.
OUT_OF_DOMAIN
Résultat hors domaine de validité (g ≥ r, dénominateur nul, extrapolation).
Refus ; borne de plausibilité citée.
AMBIGUOUS_INPUT
Entrée interprétable de plusieurs façons (base de jours, devise, nominal/réel).
Demander la précision ; aucun défaut silencieux.
A.7 Principes transversaux à figer tôt
Principe
Règle
Conventions
Taux (simple ou composé, nominal ou effectif), base de jours, rendements arithmétiques ou log, devise de référence, fuseaux, calendriers, annualisation (252 / 365).
Données manquantes
Refuser, interpoler ou dégrader explicitement ; jamais combler en silence. Tout traitement est écrit dans checks et warnings.
Graphe de dépendances
Un seul outil N1 par formule, réutilisé partout, pour éviter les divergences entre familles.
Jeux de tests de référence
Exemples manuels ou issus de la littérature pour chaque outil, avant tout code.
Versionnement
Un changement de formule ou de convention crée une nouvelle version ; les anciens résultats restent reproductibles.
Paramétrage réglementaire
Formules et seuils réglementaires paramétrés par texte, juridiction et version ; jamais codés en dur.
Point-in-time
Données datées par date de publication et vintage ; aucune donnée révisée pour simuler le passé.
Archivage des prévisions
Journal immuable des prévisions pour évaluation ex post.
A.8 Règles d’or AQE
	•	Un agent ne cite jamais un chiffre qui ne vienne pas de l’enveloppe de résultat.
	•	Aucun calcul n’est inventé ni « raisonné » par le modèle de langage : tout calcul s’exécute dans le backend.
	•	Le choix de la méthode suit le pipeline de routage déterministe, pas le jugement libre du LLM.
	•	Échec explicite plutôt que repli silencieux ; chaque refus porte un code typé et la cause.
	•	Toute prévision porte sa baseline, son skill score et sa couverture d’intervalle ; tout stress est une projection conditionnelle, pas une prévision.
	•	Tout signal, facteur ou stratégie issu d’une exploration passe par les corrections de tests multiples (F10.5) et un protocole de backtest.
	•	Les heuristiques, indicateurs de régime et méthodes exploratoires sont étiquetés comme tels dans la sortie.
	•	Les moteurs N3 n’ont jamais une seule méthode : ils en combinent plusieurs et exposent les écarts.
	•	L’ES est la mesure principale de risque de queue ; la VaR est rapportée mais jamais agrégée par addition.
	•	Les résultats d’un moteur ne constituent pas une recommandation d’investissement.
A.9 Navigation rapide
Cliquer sur un lien pour atteindre la famille ou la partie correspondante.
F1 Mathématiques financières   ·   F2 Comptabilité et analyse financière   ·   F3 Valorisation des entreprises   ·   F4 Actions et marchés boursiers   ·   F5 Obligations et crédit   ·   F6 Cryptomonnaies et actifs numériques   ·   F7 Matières premières   ·   F8 Devises et Forex   ·   F9 Portefeuille et allocation d’actifs   ·   F10 Statistiques et probabilités   ·   F11 Économétrie et séries temporelles   ·   F12 Prévision et simulation   ·   F13 Microéconomie quantitative   ·   F14 Indices de prix et de quantités   ·   F15 Macroéconomie quantitative   ·   F16 Monnaie et système bancaire   ·   F17 Politiques économiques et monétaires   ·   F18 Commerce international   ·   F19 Risque et robustesse   ·   F20 Optimisation et recherche opérationnelle
Partie B   ·   Partie C — Dépendances   ·   Partie D — Moteurs N3   ·   Partie E — Hypothèses   ·   Partie F — Pièges transversaux   ·   Partie G — Constantes   ·   Partie H — Formulaire   ·   Partie I — Audit   ·   Partie J — Plan   ·   Annexes

Partie B — Catalogue par famille
Chaque famille suit le même gabarit : carte d’identité, sous-domaines avec outils N1 et méthodes N2, pièges et usages à éviter (avec gravité), hypothèses testables, moteurs N3 candidats, règles d’attribution.
Famille
Sous-domaines
Pièges
dont critiques
Moteurs N3
Appelle (amont)
F1 — Mathématiques financières
10
28
5
0
Aucune (famille socle)
F2 — Comptabilité et analyse financière
12
19
3
2
F1 (actualisation), F14 (prix-volume-mix), F16.4 (ratios réglementaires bancaires), F10 (tests, Benford)
F3 — Valorisation des entreprises
10
28
4
1
F1 (actualisation), F2 (agrégats), F9.3 (CAPM), F10.6 / F11 (bêta), F5 (coût de la dette, Merton), F12.9 (Monte Carlo), F15.11 (bornes de plausibilité), F19 (tornado)
F4 — Actions et marchés boursiers
12
22
4
1
F1.5 (rendements), F1.7 (options), F3 (multiples), F9.3 / F9.6 (CAPM, alpha, Sharpe), F10.5 (corrections de tests multiples), F10.6 (régression), F11.4 (GARCH, EWMA), F11.6 (cointégration), F19 (drawdown)
F5 — Obligations et crédit
10
24
2
3
F1 (actualisation, interpolation), F2 (ratios), F10.2 (copules), F13.11 (survie), F15 / F17 (r*, dette publique), F20 (calibration)
F6 — Cryptomonnaies et actifs numériques
10
24
4
2
F4.1 (vol OHLC), F4.7 (impact), F1.7 (options), F7.2 (portage), F10.2 (EVT), F19
F7 — Matières premières
12
21
2
2
F1.7 (options), F4.1 (vol OHLC), F4.6 (protocole de backtest), F5 (taux réels), F8 (devises), F11 (cointégration), F12.9 (Monte Carlo, LSM), F13.2 (élasticités), F18 (termes de l’échange)
F8 — Devises et Forex
9
19
1
2
F1.5 (rendements), F1.7 (options), F4.1, F4.6, F4.7, F7.2 (portage), F13.2, F14.9 (PPA), F15, F18
F9 — Portefeuille et allocation d’actifs
11
28
2
3
F1.5, F4.7, F10.2 / F10.8, F11.4 (DCC), F12.9 / F12.10, F13.3 (utilité), F19 (drawdown, CVaR), F20 (solveurs)
F10 — Statistiques et probabilités
12
40
8
3
F11 (stationnarité), F20 (convexité, solveurs)
F11 — Économétrie et séries temporelles
14
34
3
3
F10 (tests, bootstrap, HAC, régression)
F12 — Prévision et simulation
13
27
3
4
F10, F11, F13, F15
F13 — Microéconomie quantitative
12
22
2
3
F1.2 (actualisation), F10.6 (IV, panel), F11.9 (DiD), F20.2 (DEA)
F14 — Indices de prix et de quantités
12
21
2
3
F1.8 (déflation), F10 (régression hédonique)
F15 — Macroéconomie quantitative
11
22
2
4
F11 (Kalman, HP, régimes), F12.8 (nowcasting), F14 (indices), F13
F16 — Monnaie et système bancaire
10
22
3
4
F5 (duration, taux, crédit), F11.6 (cointégration), F12.11 (scénarios), F15 (macro), F19 (stress), F6.6 (stablecoins)
F17 — Politiques économiques et monétaires
11
20
2
4
F15.3 et F11.7 (r*, π*, output gap), F5.3 / F5.9 (ACM, OIS), F13.1 / F13.2, F15.6, F11.5, F11.9
F18 — Commerce international
12
23
1
4
F8 (change), F13.2 (élasticités), F14.9 (termes de l’échange, PPA), F15.1 (entrées-sorties), F17.6 (forme de la dynamique de dette), F10.6 / F11.9 (PPML, DiD)
F19 — Risque et robustesse
14
31
4
5
F1.7 (grecs), F4.7 (liquidité), F5 (DV01, CS01, crédit), F10.2 (copules, EVT), F11.4 (GARCH), F12.9 (Monte Carlo), F12.11, F13.6 (Shapley), F16.4 (LCR, NSFR), F20 (reverse stress)
F20 — Optimisation et recherche opérationnelle
11
22
2
5
F9.3 / F9.4 (formulations), F19.9 (reverse stress), F5.3 (courbes), F10.8 (Higham), F12.9

Comment lire les tableaux de pièges
Gr. = gravité : Critique (le moteur doit refuser ou bloquer), Élevée (alerte obligatoire dans warnings), Moyenne (mention dans limitations).
La parade est le contrôle ou la méthode alternative que la fiche doit intégrer.
Famille 1 — Mathématiques financières
F1 · Carte d’identité
Rubrique
Contenu
Rôle
Socle de calcul appelé par toutes les autres familles : valeur temps, taux, rendements, pricing par arbitrage, solveurs de racines. Aucun moteur N3 : la famille est un socle.
Appelle (amont)
Aucune (famille socle)
Appelée par (aval)
F2 (modèles prévisionnels), F3, F4, F5, F6.7, F7.4, F8.6, F9, F19
Propriétaire de
	•	Actualisation et facteurs d’actualisation
	•	Rendements et conversions de taux
	•	Bases de jours et calendriers
	•	Pricing d’options et dérivés élémentaires (BSM, Black-76, Bachelier, binomial, grecs, vol implicite)
	•	Solveurs de racines (Newton, Brent, bissection)
Contenu
10 sous-domaines · 28 pièges (dont 5 critiques) · 0 moteur(s) N3
F1 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
1.1
Conventions et fondations (à figer en premier)
	•	taux simple, composé, continu
	•	nominal vs effectif
	•	conversion de taux (équivalent, proportionnel)
	•	facteurs de capitalisation et d’actualisation
	•	bases de jours : 30/360 US, 30E/360, Act/360, Act/365F, Act/Act ISDA, Act/Act ICMA
	•	calendriers ; jour ouvré : Following, Modified Following, Preceding
—
Tout taux porte sa composition, sa base de jours et son calendrier.
1.2
Valeur temps et décision d’investissement
	•	VA, VF, VAN, TRI, MIRR
	•	XNPV, XIRR (flux irréguliers)
	•	indice de profitabilité
	•	délai de récupération simple et actualisé
	•	annuité équivalente (EAA)
	•	choix entre projets (VAN vs TRI)
	•	rationnement du capital
	•	location vs achat
	•	TCO
Contrôles : cohérence des signes de flux, unicité de la racine.
1.3
Rentes, annuités, perpétuités
	•	annuité constante (début ou fin de période)
	•	annuité croissante
	•	perpétuité
	•	perpétuité croissante (Gordon, exige g < r)
—
Contrôle g < r ; cas limite r → 0.
1.4
Emprunts et amortissement
	•	mensualité
	•	tableau d’amortissement (annuités constantes, linéaire, in fine, différé)
	•	TEG / TAEG
	•	taux variable
	•	coût total du crédit
	•	remboursement anticipé
	•	capacité d’emprunt
—
Arrondis et jours réels vs forfaitaires à paramétrer par juridiction.
1.5
Rendements et mesure de performance
	•	rendement simple, log, cumulé, annualisé
	•	moyenne arithmétique vs géométrique
	•	rendement total (dividendes réinvestis)
	•	rendement réel (Fisher exact)
	•	rendement en devise (composition du change)
	•	rendement excédentaire
	•	TWR (time-weighted)
	•	MWR (money-weighted)
	•	Dietz et Modified Dietz
Appelé par F4, F9, F19.
1.6
Taux, forwards, courbe (primitives)
	•	taux spot et forward implicite
	•	facteurs d’actualisation
	•	interpolation : linéaire, log-linéaire sur facteurs d’actualisation, spline cubique, monotone convex
—
L’ajustement de courbe (Nelson-Siegel, bootstrapping) est en F5.3 et appelle ces primitives.
1.7
Pricing par arbitrage et dérivés élémentaires
	•	forward et futures (coût de portage)
	•	parité call-put
	•	Black-Scholes-Merton (avec dividendes)
	•	Black-76
	•	Bachelier (taux bas ou négatifs)
	•	arbre binomial CRR (européen, américain)
	•	grecs
	•	volatilité implicite (inversion numérique)
—
Les dérivés n’ont pas de famille dédiée. Usages : F4.9 actions, F5 taux, F6.7 crypto, F7.4 matières, F8.6 FX, F19 risque.
1.8
Inflation et pouvoir d’achat
	•	déflation
	•	taux réel
	•	valeur réelle d’un flux
	•	indexation
—
Le choix de l’indice est tranché en F14 ; ici seulement l’application.
1.9
Épargne, retraite, actuariat élémentaire (périmètre à valider)
	•	capital cible
	•	versement périodique
	•	rentes viagères
	•	valeur actuarielle simple
—
Périmètre à valider (frontière avec F9.5 et F15.9).
1.10
Socle numérique
	•	solveurs de racines : Newton, Brent, bissection
	•	tolérances
	•	détection de non-convergence et de racines multiples
	•	arrondis
—
Les solveurs d’optimisation sont en F20.
F1 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F1-P01
Critique
1.2
TRI sur flux non conventionnels
Plusieurs changements de signe : racines multiples (Descartes) ou aucune
Compter les changements de signe ; basculer sur VAN ou MIRR ; refuser le TRI si non unique
F1-P02
Élevée
1.2
TRI pour départager des projets exclusifs de tailles ou de durées différentes
Ignore l’échelle ; suppose un réinvestissement au TRI
VAN incrémentale ; EAA pour durées différentes
F1-P03
Moyenne
1.2
Délai de récupération simple
Ignore la valeur temps et les flux postérieurs
Version actualisée ; étiqueter « heuristique »
F1-P04
Critique
1.2
Fonction VAN de type tableur appliquée à un flux initial en t=0
La fonction actualise le premier flux d’une période : résultat décalé d’un facteur (1+r)
Convention t=0 / t=1 explicite dans l’entrée ; test de référence
F1-P05
Élevée
1.2
XIRR/XNPV avec 365 jours imposés
Act/365 fixe ≠ convention du contrat
Base de jours paramétrable, citée dans trace
F1-P06
Élevée
1.1
Mélanger taux nominal et effectif ou périodicités différentes
Taux annuel appliqué à des flux mensuels : erreur de plusieurs pour cent sur la valeur
Hypothèse testable « périodicité taux = périodicité flux » ; conversion explicite
F1-P07
Élevée
1.1
Base de jours et règle de fin de mois ignorées
Act/360 vs Act/365 : environ 1,4 % d’écart d’intérêts ; années bissextiles
Base obligatoire dans l’enveloppe ; golden tests sur dates bissextiles
F1-P08
Moyenne
1.1
Jours ouvrés et fériés non gérés
Date de paiement décalée, intérêts faux
Calendriers versionnés par place ; Modified Following par défaut
F1-P09
Critique
1.3
Gordon avec g ≥ r
Valeur infinie ou négative absurde
Refus OUT_OF_DOMAIN ; g ≤ borne de croissance nominale potentielle (F15.11)
F1-P10
Élevée
1.3
Annuité quand r → 0
Division par zéro ou instabilité
Cas limite n·PMT ; test de propriété
F1-P11
Élevée
1.4
TEG/TAEG calculé sans tous les frais ni les bons jours
Coût réel sous-estimé, non conforme
Paramétrage juridiction ; frais obligatoires inclus ; arrondi légal
F1-P12
Moyenne
1.4
Mensualité arrondie puis solde final non nul
Résidu d’arrondi cumulé
Ajustement de la dernière échéance ; arithmétique décimale
F1-P13
Critique
1.5
Moyenne arithmétique pour projeter un rendement composé
Volatility drag : surestime la richesse finale (≈ σ²/2 par an)
Géométrique pour la richesse ; arithmétique pour l’espérance sur une période
F1-P14
Élevée
1.5
Annualisation incohérente (252 vs 365 jours)
Actions 252, crypto 365
Fréquence d’annualisation dans l’entrée ; défaut par classe d’actifs
F1-P15
Élevée
1.5
MWR pour juger un gérant qui ne contrôle pas les flux
Le timing des flux client contamine
TWR pour le gérant, MWR pour l’investisseur
F1-P16
Moyenne
1.5
Additionner des rendements simples multi-périodes
Non additifs
Log-rendements ou chaînage géométrique
F1-P17
Élevée
1.5
Rendement réel = nominal − inflation
Erreur croissante quand taux/inflation élevés
Fisher exact (1+n)/(1+π) − 1
F1-P18
Élevée
1.5
Rendement en devise = rendement local + rendement du change
Terme croisé ignoré
(1+r_loc)(1+r_fx) − 1
F1-P19
Élevée
1.6
Interpolation linéaire sur les taux
Forwards discontinus ou négatifs
Log-linéaire sur facteurs d’actualisation ou monotone convex ; test des forwards
F1-P20
Moyenne
1.6
Extrapolation hors courbe observée
Aucune information de marché
Refuser ou signaler ; UFR en F5.3
F1-P21
Critique
1.7
Black-Scholes sur options américaines avec dividendes discrets importants
Exercice anticipé non modélisé
Binomial ou PDE ; alerte au-delà d’un seuil de dividende
F1-P22
Élevée
1.7
Black-76 log-normal avec taux négatifs
Sous-jacent supposé strictement positif
Bachelier ou shifted lognormal
F1-P23
Élevée
1.7
Volatilité historique utilisée comme paramètre de prix
Le marché prix sur la vol implicite
Vol implicite ; si historique, l’étiqueter
F1-P24
Moyenne
1.7
Inversion de vol implicite hors bornes d’arbitrage ou très hors/dans la monnaie
Vega ≈ 0 : non-convergence
Vérifier bornes d’arbitrage ; Brent borné ; code NON_CONVERGENCE
F1-P25
Élevée
1.7
Parité call-put ou BSM en ignorant dividendes et coût d’emprunt
Forward faux
Forward = S·e^((r−q)T), q implicite
F1-P26
Élevée
1.8
Déflater avec un indice inadapté (IPC pour un flux sectoriel)
Pouvoir d’achat ≠ coût réel du flux
Indice choisi via F14 et documenté
F1-P27
Élevée
1.10
Newton sans garde-fous
Divergence, racine non physique
Brent borné ; tolérances ; détection de racines multiples
F1-P28
Moyenne
1.10
Flottants binaires pour des montants
Erreurs d’arrondi cumulées
Décimal pour la monnaie ; tolérance de comparaison
F1 · Hypothèses testables et contrôles
	•	cohérence des signes de flux
	•	unicité de la racine
	•	g < r
	•	périodicité cohérente entre taux et flux
	•	absence d’arbitrage (facteurs d’actualisation décroissants)
F1 · Moteurs N3 candidats
Aucun moteur N3 : la famille est un socle appelé par toutes les autres.
F1 · Règles d’attribution et notes
	•	Règle de propriété : chaque outil N1 vit dans une seule famille ; les autres l’appellent.
	•	Les dérivés n’ont pas de famille dédiée : pricing par arbitrage en F1.7, usages dans les familles utilisatrices.
Famille 2 — Comptabilité et analyse financière
F2 · Carte d’identité
Rubrique
Contenu
Rôle
Normaliser les états financiers, calculer agrégats et ratios, diagnostiquer rentabilité, liquidité, structure, qualité des résultats et risque de défaillance.
Appelle (amont)
F1 (actualisation), F14 (prix-volume-mix), F16.4 (ratios réglementaires bancaires), F10 (tests, Benford)
Appelée par (aval)
F3 (agrégats, FCFF), F5.8 (analyse émetteur), F12.8 (prévision entreprise), F13.10 (CAC/LTV)
Propriétaire de
	•	Agrégats (EBITDA, NOPAT, FCFF, BFR, dette nette)
	•	Ratios de rentabilité, liquidité, solvabilité
	•	Décomposition de Dupont
	•	Scores de défaillance et de qualité comptable
	•	Levier opérationnel et point mort
Contenu
12 sous-domaines · 19 pièges (dont 3 critiques) · 2 moteur(s) N3
F2 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
2.1
Normalisation des états financiers
—
	•	reclassement (bilan fonctionnel vs financier)
	•	soldes intermédiaires de gestion
	•	tableau de flux (méthodes directe et indirecte)
	•	retraitements : IFRS 16, crédit-bail, provisions, impôts différés, exceptionnels, pensions, R&D, rémunération en actions
	•	normalisation du résultat (quality of earnings)
	•	passage LTM / TTM
Contrôles : bilan équilibré, réconciliation flux/bilan, unités (milliers/millions), devise, signes, détection de restatements.
2.2
Agrégats et soldes
	•	EBITDA, EBITDAR, EBIT, NOPAT
	•	CAF
	•	BFR et BFR normatif
	•	FRNG
	•	dette nette
	•	capital investi, capital employé
	•	FCFF, FCFE, FCF
—
Définitions figées une fois ; appelées par F3.
2.3
Rentabilité
	•	marges (brute, opérationnelle, nette, EBITDA, FCF)
	•	ROE, ROA, ROCE, ROIC
	•	cash conversion
	•	décomposition de Dupont (3 et 5 facteurs)
	•	effet de levier financier
ROIC comparé au WACC (F3).
2.4
Liquidité et cycle d’exploitation
	•	current, quick et cash ratios
	•	DSO, DIO, DPO
	•	cycle de conversion de trésorerie
	•	BFR en jours de CA
—
Saisonnalité à traiter.
2.5
Solvabilité et structure financière
	•	dette / fonds propres
	•	dette nette / EBITDA
	•	couverture des intérêts (EBIT, EBITDA)
	•	DSCR
	•	FFO / dette
	•	dette / CAF
	•	autonomie financière
—
Version pre/post IFRS 16 explicite.
2.6
Efficacité
rotation des actifs, stocks, créances, immobilisations
—
Convention moyenne de période vs fin de période à fixer.
2.7
Croissance
	•	CAGR
	•	analyses horizontale et verticale (common-size)
	•	taux de croissance soutenable (ROE × rétention) et interne
décomposition croissance organique / externe / change
—
2.8
Levier opérationnel et point mort
	•	marge sur coût variable
	•	seuil de rentabilité
	•	marge de sécurité
	•	DOL, DFL, DTL
	•	direct costing vs coûts complets
	•	ABC
—
2.9
Scores de défaillance et de qualité comptable
—
	•	Altman Z (original manufacturier, Z′ non coté, Z″ non-manufacturier et émergents)
	•	Ohlson
	•	Zmijewski
	•	Springate
	•	Taffler
	•	scores français (Conan-Holder, Banque de France)
	•	Piotroski F-score
	•	Beneish M-score
	•	accruals de Sloan
Traiter comme indices, non comme preuves. Loi de Benford : dépistage seulement (F10.12).
2.10
Analyse sectorielle spécifique
	•	Banques : NIM, cost-to-income, CET1, NPL, taux de couverture, LCR, NSFR, densité de RWA, ROTE (propriété F16.4)
	•	Assurances : combined ratio, loss ratio, ratio SCR (Solvabilité II)
	•	Immobilier : FFO, AFFO, LTV, ICR, taux d’occupation
	•	SaaS : ARR, NRR, churn, CAC/LTV, Rule of 40, burn multiple
	•	Distribution : LFL, ventes au m²
	•	Utilities : RAB
	•	Mines : AISC
—
Les ratios industriels classiques sont invalides pour les établissements financiers.
2.11
Modélisation prévisionnelle des comptes
—
	•	modèle à trois états liés
	•	pourcentage du CA
	•	besoin de financement externe (EFN)
	•	pro forma
Lien F12.8 (approche par drivers).
2.12
Ponts d’analyse
—
	•	EBITDA bridge
	•	analyse prix-volume-mix (F14.11)
	•	analyse des écarts budgétaires
—
F2 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F2-P01
Critique
2.9
Altman original appliqué à une banque, une assurance ou une société de services
Coefficients calibrés sur des manufacturières cotées américaines
Choisir Z / Z′ / Z″ selon le profil ; refuser hors échantillon ; étiqueter « indice, non preuve »
F2-P02
Élevée
2.9
Seuils de scores utilisés comme verdict
Scores datés, dépendants du pays et du secteur
Afficher score + zone + calibrage ; comparer aux PD de marché (F5.6, F5.7)
F2-P03
Élevée
2.9
Beneish M-score hors de son champ
Seuil calibré sur manufacturières américaines ; faux positifs
Dépistage uniquement ; compléter par accruals de Sloan
F2-P04
Moyenne
2.9
Benford comme preuve de fraude
Inapplicable aux petites séries ou données bornées
Étiqueter dépistage (F10.12)
F2-P05
Élevée
2.1
Mélanger normes comptables (IFRS / US GAAP, FIFO / LIFO)
Agrégats non comparables
Normaliser ou signaler la non-comparabilité
F2-P06
Critique
2.1
Ignorer IFRS 16 dans dette nette / EBITDA
EBITDA gonflé et dette modifiée selon le référentiel
Version pre/post IFRS 16 explicite ; EBITDAR pour comparer
F2-P07
Élevée
2.1
Unités (milliers/millions) et devises mélangées
Facteur 1000 invisible
Contrôle d’unité à l’entrée ; checks de cohérence bilan / compte de résultat
F2-P08
Élevée
2.1
Restatements et chiffres pro forma non repérés
Séries non homogènes
Vintage des comptes (point-in-time) ; flag restatement
F2-P09
Élevée
2.1
TTM obtenu en additionnant des trimestres sans rebase
Saisonnalité et changements de périmètre
LTM = exercice + cumul courant − cumul précédent ; périmètre constant
F2-P10
Critique
2.2
Ratios à dénominateur nul ou négatif (ROE avec fonds propres négatifs)
Signe inversé = bonne performance apparente
OUT_OF_DOMAIN ou ratio « non significatif »
F2-P11
Élevée
2.2
EBITDA présenté comme proxy de cash-flow
Ignore BFR, capex, impôts, intérêts
Toujours accompagner de FCF et cash conversion
F2-P12
Moyenne
2.6
Ratios sur fin de période vs moyenne
Écarts importants en forte croissance
Convention paramétrée ; défaut moyenne
F2-P13
Élevée
2.10
Ratios industriels (BFR, dette nette/EBITDA) sur banques ou assurances
La dette est un intrant pour un établissement financier
Router vers F16.4 ou ratios sectoriels
F2-P14
Moyenne
2.10
Définitions hétérogènes (ARR, churn, LFL)
Propres à chaque société
Documenter la définition ; comparer seulement si identiques
F2-P15
Élevée
2.7
CAGR sur base nulle ou négative, ou deux points seuls
Indéfini ou trompeur ; ignore la trajectoire
Refuser ; fournir aussi la pente log-linéaire
F2-P16
Élevée
2.7
Croissance totale confondue avec croissance organique
M&A et change faussent la performance
Décomposition organique / périmètre / change
F2-P17
Moyenne
2.8
Point mort avec structure de coûts supposée linéaire
Coûts par paliers, mix produits
Calcul par mix ; sensibilité
F2-P18
Élevée
2.11
Modèle en % du CA pour une entreprise à coûts fixes ou en changement d’échelle
Linéarité fausse
Séparer fixe et variable ; sensibilité
F2-P19
Moyenne
2.12
Pont EBITDA sans traitement du terme croisé prix × volume
Allocation arbitraire
Choix explicite : séquentiel, symétrique ou Shapley (F14.11)
F2 · Hypothèses testables et contrôles
	•	comparabilité des normes (IFRS vs US GAAP, FIFO vs LIFO)
	•	saisonnalité
	•	dénominateurs non nuls et positifs
	•	absence de croissance externe forte non retraitée
	•	unités et devise cohérentes
F2 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Diagnostic financier complet
Rentabilité, liquidité, structure, qualité des résultats, risque de défaillance
F2.1–2.10, F3.1 (WACC), F5.6, F19.11
Qualité des résultats et détection de manipulation
Accruals, Beneish, Piotroski, Benford (dépistage), retraitements
F2.1, F2.9, F10.12
F2 · Règles d’attribution et notes
	•	CET1, LCR, NSFR, RWA et leverage ratio sont propriété de F16.4 ; F2.10 les appelle.
	•	Décomposition prix-volume-mix : propriétaire F14.11, appelée par F2.12.
Famille 3 — Valorisation des entreprises
F3 · Carte d’identité
Rubrique
Contenu
Rôle
Estimer la valeur d’une entreprise ou d’un titre par plusieurs méthodes (flux, multiples, patrimoine, investisseur, non coté, M&A) et exposer l’écart entre méthodes.
Appelle (amont)
F1 (actualisation), F2 (agrégats), F9.3 (CAPM), F10.6 / F11 (bêta), F5 (coût de la dette, Merton), F12.9 (Monte Carlo), F15.11 (bornes de plausibilité), F19 (tornado)
Appelée par (aval)
F2 (ROIC vs WACC), F4 (valorisation de marché), F5.8, F19.11
Propriétaire de
	•	WACC
	•	DCF (FCFF, FCFE, APV), DDM
	•	Valeur terminale
	•	Multiples et comparables
	•	LBO
	•	Football field
Contenu
10 sous-domaines · 28 pièges (dont 4 critiques) · 1 moteur(s) N3
F3 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
3.1
Coût du capital
	•	CAPM (outil porté par F9.3)
	•	bêta : régression (F10.6), désendettement / réendettement Hamada, bêta sectoriel, bottom-up, ajustements Blume et Vasicek
	•	prime de risque : historique, implicite
	•	prime de risque pays
	•	prime de taille
	•	Fama-French 3 ou 5 facteurs
	•	build-up pour le non coté
	•	coût de la dette : YTM, spread synthétique par notation
WACC cible vs réel
Contrôle : circularité valeur / structure de capital (itération ou APV).
3.2
Actualisation de flux
—
	•	DCF FCFF (WACC)
	•	DCF FCFE (Ke)
	•	APV
	•	capital cash flows
	•	DDM : Gordon, 2 stades, H-model, 3 stades
	•	résultat résiduel / EVA / Edwards-Bell-Ohlson
	•	DCF multi-scénarios pondérés
	•	convention de milieu d’année
	•	Valeur terminale : Gordon, multiple de sortie, value driver NOPAT×(1 − g/RONIC)/(WACC − g), convergence / fade
Contrôles : g < taux sans risque et ≤ croissance nominale du PIB ; part de la VT dans l’EV ; ROIC terminal vs WACC ; multiples implicites ; sensibilité WACC × g.
3.3
Méthodes relatives
	•	calendarisation
	•	LTM / NTM
	•	moyenne, médiane, moyenne tronquée
	•	régression de multiples (P/B vs ROE, EV/Sales vs marge et croissance)
	•	décote d’illiquidité
	•	prime de contrôle
	•	décote de holding
	•	comparables boursiers
	•	transactions précédentes
	•	multiples : P/E, EV/EBITDA, EV/EBIT, EV/Sales, P/B, P/TBV, EV/FCF, PEG
	•	sectoriels : P/NAV, P/FFO, EV/ARR, EV/EBITDAR
—
3.4
Méthodes patrimoniales
—
	•	ANCC, ANR
	•	valeur de liquidation (ordonnée, forcée)
	•	valeur de remplacement
	•	SOTP
	•	NAV de holdings
	•	méthodes mixtes et goodwill (rente de goodwill, UEC)
—
3.5
Méthodes « investisseur » et value
—
	•	méthode Buffett (owner earnings, marge de sécurité)
	•	formule et Graham Number √(22,5 × BPA × ANPA)
	•	net-net (NCAV)
	•	Earnings Power Value (Greenwald)
	•	Magic Formula
	•	CAPE de Shiller
	•	Q de Tobin
	•	valeur Lynch (PEG)
	•	reverse DCF (anticipations implicites, Mauboussin)
—
3.6
Non coté et capital-investissement
—
	•	LBO (sources et emplois, cash sweep, TRI et MOIC, sensibilité entrée/sortie)
	•	méthode VC
	•	First Chicago
	•	PWERM
	•	OPM pour classes d’actions
	•	build-up
	•	waterfall et cap table
	•	heuristiques pré-revenu : Berkus, scorecard, risk factor summation
Les heuristiques pré-revenu sont étiquetées heuristiques, pas valorisation.
3.7
Sectoriel
—
	•	Banques : DDM et excess return, P/TBV vs ROTE
	•	Assurances : embedded value
	•	Immobilier : NAV et cap rate
	•	Pétrole / gaz : PV-10 des réserves
	•	Mines : NPV par actif
	•	Pharma / biotech : rNPV (probabilité de succès par phase)
	•	Cycliques : normalisation mid-cycle
—
3.8
Fusions-acquisitions
—
	•	valeur des synergies et coûts d’intégration
	•	relution / dilution du BPA
	•	ratio d’échange
	•	contribution analysis
	•	synergies de point mort
	•	PPA / goodwill
—
3.9
Capital structure et titres dilutifs
	•	nombre d’actions dilué (treasury stock method, if-converted)
	•	valeur de marché de la dette
	•	modèle de Merton (pont F5 / F19)
	•	valeur en détresse (reorganization value, DCF avec probabilité de défaut)
—
3.10
Synthèse
—
	•	football field
	•	triangulation pondérée
	•	intervalles de valeur (Monte Carlo, F12)
	•	tornado (F19)
Fourchette plutôt que point unique.
F3 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F3-P01
Critique
3.2
DCF/FCFF pour une banque ou une assurance
La dette est un intrant opérationnel ; FCFF mal défini
DDM ou excess return (3.7)
F3-P02
Critique
3.2
Valeur terminale avec g ≥ WACC ou g > croissance nominale potentielle
Valeur infinie ; économie absorbée
Refuser ; g ≤ borne F15.11
F3-P03
Critique
3.2
Valeur terminale > 75-80 % de l’EV sans alerte
Le résultat est l’hypothèse terminale
Warning obligatoire ; afficher part de la VT et multiples implicites
F3-P04
Élevée
3.2
WACC avec pondérations comptables ou coût de la dette historique
Il faut valeurs de marché et structure cible
Valeurs de marché ; cible ; itérer ou APV
F3-P05
Élevée
3.2
Incohérence nominal / réel ou devise entre flux et taux
Flux réels actualisés à taux nominal
Contrôle devise × nominal/réel × périodicité
F3-P06
Élevée
3.2
DCF sans flux prévisibles ou à FCF négatif durable
Valeur dominée par la VT
VC, rNPV, options réelles (F12.12)
F3-P07
Élevée
3.2
ROIC terminal > WACC indéfiniment
Avantage concurrentiel éternel non défendable
Fade du ROIC vers le WACC ; RONIC = WACC en base
F3-P08
Moyenne
3.2
Convention de milieu d’année oubliée ou mal appliquée à la VT
Biais d’environ (1+WACC)^0,5
Convention paramétrée ; test de référence
F3-P09
Élevée
3.1
Bêta d’une seule régression à bruit élevé
Erreur-type large ; titres illiquides
Bêta sectoriel désendetté ; Blume / Vasicek ; Dimson (F4.1)
F3-P10
Élevée
3.1
Prime de risque historique d’une fenêtre unique ou prime pays double-comptée
Dépend de la fenêtre ; risque pays déjà dans les flux
Prime implicite ; documenter source et fenêtre
F3-P11
Moyenne
3.1
Taux sans risque de devise ou maturité différentes des flux
Incohérence
Même devise et durée comparable
F3-P12
Moyenne
3.1
Prime de taille appliquée sans test de stabilité
Effet instable
Optionnelle ; test de stabilité
F3-P13
Critique
3.3
P/E avec bénéfices négatifs ou proches de zéro
Ratio sans signification
Refuser ; EV/Sales, EV/EBITDA ou DCF
F3-P14
Élevée
3.3
EV/EBITDA entre sociétés de normes ou d’intensité capitalistique différentes
IFRS 16, capex, D&A
Normaliser ; EV/EBIT ou EV/(EBITDA − capex)
F3-P15
Élevée
3.3
PEG avec croissance négative ou non soutenable
Valeur incohérente
Refuser ; croissance normalisée
F3-P16
Élevée
3.3
Moyenne de multiples dominée par des outliers
Petit échantillon
Médiane ou tronquée ; au moins 5 comparables ; afficher la dispersion
F3-P17
Élevée
3.3
Mélange de multiples LTM et NTM, exercices non calendarisés
Décalage temporel
Calendariser ; cohérence des périodes
F3-P18
Moyenne
3.3
Prime de contrôle et décote d’illiquidité empilées mécaniquement
Chevauchement
Justifier ; pas d’empilement automatique
F3-P19
Élevée
3.4
ANR pour une société de services à valeur immatérielle
Actifs comptables ≠ valeur
Goodwill ou DCF ; ANR en plancher seulement
F3-P20
Élevée
3.5
Graham Number pour une entreprise à peu d’actifs tangibles
Formule bâtie sur actifs tangibles
Refuser ; EPV ou DCF
F3-P21
Moyenne
3.5
CAPE ou Q de Tobin comme signal de timing
Indicateurs de régime, peu fiables à court terme
Étiqueter indicateur de contexte
F3-P22
Élevée
3.5
Marge de sécurité appliquée à une valeur intrinsèque fragile
Fausse précision
Fourchette ; reverse DCF
F3-P23
Élevée
3.6
Heuristiques pré-revenu présentées comme valorisation
Pas de fondement quantitatif
Étiqueter « heuristique »
F3-P24
Élevée
3.6
LBO avec multiples d’entrée et de sortie identiques et levier maximal
TRI de façade
Sensibilité au multiple de sortie ; test de levier soutenable (DSCR)
F3-P25
Moyenne
3.7
rNPV avec probabilités de succès génériques
La PoS dépend de la phase et de l’indication
Sourcer par phase et indication
F3-P26
Élevée
3.8
Synergies sans coûts d’intégration ni calendrier
Valeur créée surestimée
Synergies nettes actualisées avec montée en charge
F3-P27
Moyenne
3.9
Nombre d’actions non dilué malgré options ou convertibles dans la monnaie
Valeur par action surestimée
Treasury stock method ; if-converted
F3-P28
Moyenne
3.10
Moyenne pondérée ad hoc masquant l’écart entre méthodes
Faux consensus
Afficher la fourchette et l’écart ; pondérations documentées
F3 · Hypothèses testables et contrôles
	•	flux prévisibles
	•	structure de capital stable ou modélisée
	•	g < r
	•	comparables réellement comparables
	•	normes comptables homogènes
	•	cohérence nominal / réel et devise
F3 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Évaluation d’entreprise (moteur central)
Sélectionne, selon le profil (cotée ou non, financière ou industrielle, flux positifs ou négatifs, cyclique ou non), un jeu de méthodes (DCF + multiples + patrimoniale ou Buffett) ; calcule les écarts ; signale les méthodes écartées et pourquoi ; rend une fourchette
F1, F2, F9.3, F10, F11, F12.9, F15.11, F19.11
F3 · Règles d’attribution et notes
	•	CAPM propriété de F9 ; bêta propriété de F10.6 / F11 ; WACC propriété de F3 (appelé par F2 et F5).
	•	Merton propriété de F5.7 ; appelé par F3.9 et F19.
Famille 4 — Actions et marchés boursiers
F4 · Carte d’identité
Rubrique
Contenu
Rôle
Rendement, risque, facteurs, signaux, microstructure, indices, options (usages), événements, positionnement, ETF. Aucune recommandation : des résultats structurés.
Appelle (amont)
F1.5 (rendements), F1.7 (options), F3 (multiples), F9.3 / F9.6 (CAPM, alpha, Sharpe), F10.5 (corrections de tests multiples), F10.6 (régression), F11.4 (GARCH, EWMA), F11.6 (cointégration), F19 (drawdown)
Appelée par (aval)
F6, F7, F8 (volatilité OHLC), F9 (liquidité), F19 (impact de marché)
Propriétaire de
	•	Estimateurs de volatilité OHLC (4.1)
	•	Impact de marché et microstructure (4.7)
	•	Signaux techniques (4.6)
	•	Études d’événements (4.10)
	•	Facteurs de style (4.5)
Contenu
12 sous-domaines · 22 pièges (dont 4 critiques) · 1 moteur(s) N3
F4 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
4.1
Rendement, risque et prix ajustés
	•	ajustement des splits et dividendes
	•	rendements prix vs total return
	•	volatilité : close-to-close, Parkinson, Garman-Klass, Rogers-Satchell, Yang-Zhang (EWMA : F11.4 ; GARCH : F11)
	•	drawdown (propriété F19)
	•	bêta : OLS, Dimson (titres illiquides), glissant
	•	alpha de Jensen, tracking error, information ratio (propriété F9.6)
—
Les estimateurs OHLC restent ici ; F6, F7, F8 les réutilisent.
4.2
Opérations sur titres
	•	TERP et valeur théorique du droit de souscription
	•	spin-off
	•	rachats d’actions
	•	nombre d’actions dilué
—
—
4.3
Dividendes et rendement actionnaire
	•	rendement
	•	payout
	•	couverture du dividende
	•	croissance
	•	total shareholder yield (dividendes + rachats + désendettement)
criblage « dividend aristocrats »
—
4.4
Valorisation de marché et indicateurs de régime
	•	earnings yield
	•	CAPE
	•	Q de Tobin
	•	Buffett indicator (capitalisation / PIB)
	•	prime de risque implicite
	•	yield gap
—
Partage : le calcul d’un multiple relève de F2 / F3, son interprétation au niveau marché est ici.
4.5
Facteurs et styles
	•	tri par quantiles
	•	portefeuilles long-short
	•	régression multifactorielle
	•	analyse de style (Sharpe)
	•	Fama-French 3 / 5, Carhart
	•	value, size, momentum 12-1
	•	qualité (profitabilité, Novy-Marx)
	•	faible volatilité / BAB
	•	investissement (CMA)
	•	liquidité (Amihud, Pastor-Stambaugh)
Tests de stabilité et coûts de transaction obligatoires.
4.6
Signaux techniques et quantitatifs
SMA, EMA, MACD, RSI, stochastique, Bollinger, ATR, ADX, OBV, VWAP, Donchian, Ichimoku
	•	momentum time-series et cross-sectional
	•	retour à la moyenne (z-score, Ornstein-Uhlenbeck)
	•	breakout
	•	paires et cointégration (F11.6)
Protocole de backtest obligatoire (look-ahead, survivorship, coûts, data snooping : White reality check, Deflated Sharpe). Résultat étiqueté « signal, non preuve ».
4.7
Microstructure et liquidité
	•	spread coté, effectif, réalisé
	•	Amihud
	•	estimateur de Roll
	•	ADV
	•	jours de liquidation
	•	flottant
	•	rotation
	•	modèle d’impact de marché (racine carrée, Almgren-Chriss)
	•	implementation shortfall
	•	coût d’exécution TWAP / VWAP
Borne de taille de position ; liens F9 et F19.
4.8
Indices et marché
	•	construction d’indices (capitalisation, flottant, équipondéré, prix-pondéré, fondamental)
	•	rebalancement
	•	versions TR / NR / PR
	•	concentration (HHI, poids du top 10)
	•	largeur de marché (advance/decline, % au-dessus de la MM200)
	•	méthodologie de type VIX (variance implicite model-free)
—
—
4.9
Options sur actions (usages)
	•	surface de volatilité (SVI)
	•	smile et skew
	•	term structure
	•	prime de risque de variance
	•	put/call ratio
	•	payoffs : covered call, protective put, collar, straddle, spreads, condor
—
Le pricing est en F1.7.
4.10
Études d’événements
—
	•	rendements anormaux (modèle de marché), CAR, tests de significativité
	•	surprise de résultat (SUE) et PEAD
	•	IPO (underpricing)
	•	inclusion d’indice
—
4.11
Positionnement
	•	short interest
	•	days-to-cover
	•	frais d’emprunt
	•	transactions d’initiés
	•	détention institutionnelle
—
—
4.12
ETF et fonds
	•	prime / décote vs NAV
	•	tracking difference et tracking error
	•	TER
	•	effet de la réplication
—
—
F4 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F4-P01
Critique
4.1
Prix non ajustés des splits et dividendes
Rendements faux (un split 2:1 donne −50 %)
Prix ajustés ; contrôle contre les opérations sur titres
F4-P02
Élevée
4.1
Estimateurs OHLC (Parkinson, Garman-Klass) avec gaps d’ouverture importants
Supposent un processus continu : volatilité sous-estimée
Yang-Zhang ou correction des gaps
F4-P03
Élevée
4.1
Bêta OLS sur titres peu liquides
Trading asynchrone : biais baissier
Dimson ou Scholes-Williams
F4-P04
Moyenne
4.1
Annualisation √252 sur des données hebdomadaires ou mensuelles
Mauvais facteur
Fréquence des données explicite dans l’entrée
F4-P05
Élevée
4.4
Fed model ou Buffett indicator comme signal de timing
Relations instables, très peu de cycles
Étiqueter « indicateur de contexte »
F4-P06
Critique
4.5
Facteurs publiés pris pour acquis
Déclin post-publication, data mining
Tests de stabilité, coûts, Deflated Sharpe, seuil t > 3 (F10.5)
F4-P07
Élevée
4.5
Long-short sans coûts d’emprunt ni de transaction
Alpha brut illusoire
Coûts de 4.7 et frais d’emprunt de 4.11
F4-P08
Moyenne
4.5
Momentum 12-1 sans exclusion du dernier mois
Reversal court terme
Skip-month systématique
F4-P09
Critique
4.6
Backtest sans contrôle du look-ahead et du survivorship bias
Résultats irréalistes
Données point-in-time ; univers historique incluant les radiés
F4-P10
Critique
4.6
Essai de nombreux indicateurs ou paramètres sans correction
Faux positifs quasi certains (data snooping)
White RC, SPA, Deflated Sharpe, PBO (F10.5)
F4-P11
Élevée
4.6
Optimisation de paramètres sur tout l’échantillon
Surapprentissage
Walk-forward ; purged k-fold (F10.6)
F4-P12
Élevée
4.6
Z-score de retour à la moyenne sur série non stationnaire
Pas de retour à la moyenne réel
Tests F11.2 ; demi-vie OU ; test de cointégration glissant (F11.6)
F4-P13
Moyenne
4.6
Paramètres techniques standards sans justification
Choix arbitraire
Étude de sensibilité des paramètres
F4-P14
Élevée
4.7
Spread coté pris pour coût d’exécution
Ignore taille et impact
Modèle d’impact ; implementation shortfall
F4-P15
Élevée
4.7
Liquidité moyenne (ADV, Amihud) utilisée pour dimensionner en stress
La liquidité de stress est bien inférieure
Stress de liquidité (F19.6)
F4-P16
Moyenne
4.8
Versions TR / NR / PR confondues
Écarts de performance (dividendes, fiscalité)
Version d’indice dans l’entrée
F4-P17
Élevée
4.9
Skew lu sans corriger dividendes et financement
Forward erroné
Forward implicite (F1.7)
F4-P18
Élevée
4.10
Événements aux fenêtres qui se chevauchent
Rendements anormaux contaminés
Fenêtres propres ; erreurs-types robustes
F4-P19
Moyenne
4.10
Modèle de marché estimé sur une fenêtre contenant l’événement
Biais
Fenêtre d’estimation antérieure
F4-P20
Moyenne
4.11
Short interest publié avec décalage pris pour une donnée temps réel
Look-ahead
Date de publication, non date de référence
F4-P21
Élevée
4.12
Tracking difference confondue avec tracking error
Concepts distincts
Les deux, avec définitions
F4-P22
Élevée
4.12
Prime / décote d’ETF mesurée avec une NAV non synchrone
Prime artificielle (marchés sous-jacents fermés)
NAV indicative intraday ; horodatages
F4 · Hypothèses testables et contrôles
	•	stationnarité des rendements
	•	hétéroscédasticité
	•	autocorrélation (momentum)
	•	liquidité suffisante
	•	absence de biais de survie
F4 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Profil d’un titre
Réunit valorisation, facteurs, risque, liquidité et signaux ; ne produit pas de recommandation
F3, F4.5, F4.7, F11.4, F19
F4 · Règles d’attribution et notes
	•	Alpha de Jensen, tracking error, information ratio et Sharpe sont propriété de F9.6.
	•	Drawdown est propriété de F19.
	•	Backtest : un des trois protocoles de validation à harmoniser (F4.6, F12.13, F19.4).
Famille 5 — Obligations et crédit
F5 · Carte d’identité
Rubrique
Contenu
Rôle
Pricing et sensibilité des obligations, courbes, modèles de taux, spreads, modèles de défaut et de perte, analyse d’émetteur, marchés monétaires, portefeuilles obligataires.
Appelle (amont)
F1 (actualisation, interpolation), F2 (ratios), F10.2 (copules), F13.11 (survie), F15 / F17 (r*, dette publique), F20 (calibration)
Appelée par (aval)
F3 (coût de la dette, Merton), F9, F16.4 (IRRBB), F19 (crédit, Merton)
Propriétaire de
	•	Pricing obligataire, duration, convexité
	•	Courbes des taux et modèles de taux
	•	Merton et modèles de défaut
	•	Spreads de crédit
	•	ECL IFRS 9 / CECL
Contenu
10 sous-domaines · 24 pièges (dont 2 critiques) · 3 moteur(s) N3
F5 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
5.1
Pricing et rendement
	•	prix pied de coupon et coupon couru (ICMA / ISDA)
	•	YTM (solveur)
	•	current yield
	•	yield to call, put, worst
	•	rendement money market et discount yield (T-bills)
	•	zéro-coupon
	•	FRN (discount margin)
	•	obligations indexées (rendement réel, breakeven d’inflation, ratio d’indexation, plancher de déflation)
	•	amortissables
	•	perpétuelles
	•	step-up
	•	convertibles (bond floor, parité, prime, binomial)
—
5.2
Sensibilité aux taux
	•	duration de Macaulay et modifiée
	•	duration effective
	•	key rate durations
	•	DV01 / PV01
	•	convexité
	•	approximation duration + convexité
	•	spread duration
	•	immunisation (Redington, M² de Fong-Vasicek)
	•	adossement de flux
	•	stratégies bullet / barbell / ladder
—
5.3
Courbe des taux
	•	forwards
	•	pentes (2s10s, 5s30s)
	•	butterfly
	•	indicateurs de steepening / flattening
	•	bootstrapping (obligations, swaps)
	•	Nelson-Siegel, Svensson
	•	splines (cubiques, lissage)
	•	Smith-Wilson (Solvabilité II, UFR)
	•	courbes OIS / €STR / SOFR et actualisation multi-courbes
	•	term premium (ACM)
	•	r* (HLW, partagé avec F15 / F17)
Contrôles : facteurs d’actualisation décroissants, forwards positifs (hors régime de taux négatifs), erreurs de repricing des instruments d’entrée.
5.4
Modèles de taux
—
	•	Vasicek, CIR, Hull-White, Ho-Lee, BDT, Black-Karasinski
	•	HJM, LMM
	•	SABR (volatilité)
	•	Black-76 et Bachelier pour caps, floors, swaptions
—
5.5
Options intégrées et crédit structuré
—
	•	arbre de taux et OAS (callables, putables)
	•	MBS (CPR, SMM, PSA, WAL)
	•	ABS et CLO (waterfalls) : phase ultérieure
—
5.6
Spreads et marché du crédit
	•	G-spread, I-spread, Z-spread, ASW, OAS
	•	spread CDS
	•	base CDS-obligation
	•	CS01
	•	probabilité de défaut risque-neutre et intensité de défaut (modèle réduit)
	•	recouvrement
	•	jump-to-default
Règle : spread ≈ intensité de défaut × (1 − recouvrement). Le risque-neutre ne se lit pas comme une probabilité historique (ratio λ).
5.7
Modèles de défaut et de perte
	•	perte attendue PD × LGD × EAD
	•	perte inattendue
	•	LGD
	•	taux de recouvrement par séniorité
	•	structurels (Merton, KMV et distance au défaut, Black-Cox, Leland)
	•	à intensité (Jarrow-Turnbull, Duffie-Singleton)
	•	scoring (logit / probit)
	•	matrices de transition (annualisation, générateurs)
	•	PD point-in-time vs through-the-cycle
	•	portefeuille : Vasicek ASRF, CreditMetrics, CreditRisk+, copule gaussienne, formule IRB de Bâle
	•	ECL IFRS 9 (étapes 1/2/3, 12 mois vs durée de vie), CECL
Copule gaussienne : limites documentées depuis 2008.
5.8
Analyse de l’émetteur
—
	•	corporate (couverture, levier, FFO / dette, covenants, scorecards de type agences)
	•	souverain (dynamique de la dette, DSA, espace budgétaire ; F15, F17, F18)
	•	muni (tax-equivalent yield)
La dynamique de la dette est propriété de F17.6.
5.9
Taux courts et marchés monétaires
	•	repo
	•	OIS
	•	FRA
	•	futures de taux avec ajustement de convexité
	•	chemin de taux directeurs implicite (F17)
—
—
5.10
Portefeuilles obligataires
—
	•	décomposition du rendement (carry, roll-down, variation de taux, variation de spread)
	•	rendement total sur horizon
	•	attribution (Campisi)
	•	tracking error
	•	indexation par échantillonnage stratifié
	•	LDI
	•	hedge ratio de duration
—
F5 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F5-P01
Élevée
5.1
YTM seul pour comparer des titres à options intégrées ou flux non standard
Flux contingents aux taux
OAS ; yield-to-worst
F5-P02
Élevée
5.1
Coupon couru avec mauvaise convention (ICMA vs ISDA)
Prix sale faux
Convention du titre dans l’entrée
F5-P03
Moyenne
5.1
YTM interprété comme rendement réalisé
Suppose réinvestissement au YTM
Rendement total sur horizon (5.10)
F5-P04
Élevée
5.1
Breakeven d’inflation lu comme prévision pure
Contient primes de risque et de liquidité
Étiqueter ; décomposer
F5-P05
Élevée
5.2
Duration modifiée pour des options intégrées
Les flux dépendent des taux
Duration effective
F5-P06
Élevée
5.2
Approximation duration + convexité pour de gros chocs
Erreur croissante
Repricing complet
F5-P07
Élevée
5.2
Duration de portefeuille avec seulement des déplacements parallèles
Ignore les mouvements de pente
Key rate durations
F5-P08
Moyenne
5.2
Immunisation non rebalancée
La duration dérive
Rebalancement ; test de convexité
F5-P09
Critique
5.3
Courbe aux facteurs d’actualisation non décroissants ou forwards négatifs injustifiés
Arbitrage implicite
Contrôles obligatoires ; repricing des instruments d’entrée
F5-P10
Élevée
5.3
Courbe unique pour actualiser et projeter
Post-crise : multi-courbes
Courbe OIS pour actualiser, courbe de projection dédiée
F5-P11
Moyenne
5.3
Nelson-Siegel sans contraintes ni multi-start
Instabilité des paramètres
Contraintes ; multi-start (F20.4)
F5-P12
Élevée
5.4
CIR ou modèles log-normaux en régime de taux négatifs
Positivité imposée
Modèle normal ou shifté
F5-P13
Élevée
5.4
Calibrer sur prix historiques plutôt que sur options
Incohérence avec le marché
Calibration sur caps et swaptions
F5-P14
Moyenne
5.4
Modèle à plusieurs facteurs calibré sur peu d’instruments
Sur-paramétrisation
Régularisation ; identifiabilité (F20.4)
F5-P15
Élevée
5.5
OAS avec prépaiement fixe
Le CPR dépend des taux
Modèle de prépaiement lié aux taux
F5-P16
Élevée
5.6
Spread CDS lu comme probabilité de défaut réelle
Risque-neutre ≠ historique
Ratio λ ; étiqueter « PD risque-neutre »
F5-P17
Moyenne
5.6
Base CDS-obligation sans coûts de financement ni liquidité
Écart non arbitrable
Décomposer
F5-P18
Critique
5.7
Copule gaussienne sans test de dépendance de queue
Sous-estime les défauts simultanés (2008)
Copules alternatives ; sensibilité (F10.2)
F5-P19
Élevée
5.7
Matrices de transition annualisées sans vérifier le générateur
Matrice non « embeddable »
Contrôle du générateur ; stabilité
F5-P20
Élevée
5.7
PD point-in-time confondue avec through-the-cycle
Usages réglementaire et de gestion différents
Étiquette obligatoire
F5-P21
Moyenne
5.7
IFRS 9 : critères de dégradation (SICR) mal appliqués
Provisions mal calibrées
Critères documentés
F5-P22
Élevée
5.8
Dynamique de la dette avec taux de marché au lieu du taux effectif moyen
Mesure fausse
Taux implicite effectif (F17.6)
F5-P23
Élevée
5.9
Futures de taux sans ajustement de convexité
Biais sur le forward
Ajustement obligatoire
F5-P24
Moyenne
5.10
Attribution sans séparer carry et roll-down
Lecture trompeuse
Décomposition 5.10
F5 · Hypothèses testables et contrôles
	•	absence d’arbitrage sur la courbe
	•	convergence du solveur YTM
	•	stabilité des matrices de transition
	•	qualité des cotations (liquidité, bid / ask)
F5 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Analyse de courbe et de risque de taux
Construction de courbe, forwards, pentes, duration, convexité, scénarios de chocs
F1.6, F5.2, F5.3, F20.4
Analyse crédit d’un émetteur
Ratios F2, spread de marché, PD structurelle et réduite, comparaison avec la notation
F2, F5.6, F5.7, F5.8
Risque d’un portefeuille obligataire
Décomposition du rendement, DV01 / CS01, tracking error, attribution
F5.2, F5.10, F19
F5 · Règles d’attribution et notes
	•	Merton propriété de F5 ; appelé par F3.9 et F19.
	•	Analyse survie (hazard de défaut) propriété de F13.11.
	•	Dynamique de la dette publique propriété de F17.6.
Famille 6 — Cryptomonnaies et actifs numériques
F6 · Carte d’identité
Rubrique
Contenu
Rôle
Taxonomie, données, tokenomics, valorisation on-chain et de protocoles, DeFi (AMM, prêt, perpétuels), dérivés crypto, risque spécifique, indicateurs, fiscalité. Paramètres de protocole et cadre réglementaire évoluent vite : toujours datés et versionnés.
Appelle (amont)
F4.1 (vol OHLC), F4.7 (impact), F1.7 (options), F7.2 (portage), F10.2 (EVT), F19
Appelée par (aval)
F16.9 (stablecoins, CBDC)
Propriétaire de
	•	Tokenomics (6.3)
	•	Valorisation on-chain (6.4)
	•	AMM, perte impermanente, health factor (6.6)
	•	Stablecoins (6.6)
Contenu
10 sous-domaines · 24 pièges (dont 4 critiques) · 2 moteur(s) N3
F6 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
6.1
Taxonomie et données
	•	classification (monnaie, plateforme L1 / L2, gouvernance, stablecoin, LST / LRT, RWA tokenisé, NFT)
	•	agrégation de prix multi-venues (VWAP, filtrage du wash trading)
	•	séparation données on-chain / off-chain, CEX / DEX
—
Conventions à figer : marché 24/7, horodatage UTC, annualisation sur 365 jours, choix de la source de prix.
6.2
Rendement et risque
	•	rendements log
	•	volatilité (F4.1, base 365)
	•	drawdown (F19)
	•	corrélation roulante avec actions, or, dollar
	•	dominance
	•	bêta vs BTC
—
Queues épaisses, ruptures de régime, historiques courts.
6.3
Offre et tokenomics
	•	supply circulante, totale, maximale
	•	market cap vs FDV
	•	taux d’inflation
	•	calendrier d’émission (halving tous les 210 000 blocs pour Bitcoin)
	•	burn (type EIP-1559)
	•	staking ratio
	•	vesting et unlocks (dilution à venir)
	•	vélocité
	•	concentration (Gini, coefficient de Nakamoto, top holders)
rendement réel du staking = rendement nominal − dilution par émission
—
6.4
Valorisation on-chain (Bitcoin et actifs à historique long)
	•	realized cap et realized price
	•	MVRV et MVRV Z-score
	•	NUPL
	•	SOPR
	•	Puell Multiple
	•	Mayer Multiple
	•	coût de production du mineur (hashrate, difficulté, efficacité, prix de l’énergie)
	•	Hash Ribbons
—
Stock-to-Flow et rainbow charts : heuristiques. Ces indicateurs sont des indicateurs de régime, pas des valorisations.
6.5
Valorisation de protocoles
	•	fees, revenus (avant et après incitations)
	•	P/F, P/S
	•	TVL
	•	MC/TVL
	•	NVT, NVM
	•	Metcalfe ou Metcalfe-like
	•	DCF des flux revenant aux détenteurs du token (si fee switch, rachats ou distribution réels)
	•	équation d’échange (Burniske)
	•	taux d’actualisation par comparaison au rendement de staking
—
6.6
DeFi : AMM, prêt, perpétuels, stablecoins
	•	AMM : produit constant x·y = k, impact de prix et slippage, perte impermanente IL = 2√r/(1+r) − 1 (r = ratio de prix), liquidité concentrée type Uniswap v3 (efficacité du capital, range, temps hors range)
	•	Prêt : taux d’utilisation, modèle de taux à coude, health factor = Σ(collatéral × seuil de liquidation) / dette, prix de liquidation, bonus de liquidation
	•	Perpétuels : funding rate, base mark / index, open interest, prix de liquidation selon levier et mode de marge
	•	Rendement : APR vs APY, décomposition frais / émissions / levier
	•	P&L d’un LP (frais − IL)
	•	LVR (loss-versus-rebalancing)
	•	coût de gas, MEV (sandwich) comme coût d’exécution
	•	simulation de cascade de liquidations
	•	stablecoins : écart au peg, ratio de collatéralisation, composition des réserves, probabilité de dépeg (indicateur, pas modèle prédictif)
Propriétaire des stablecoins ; F16.9 les appelle.
6.7
Dérivés crypto
	•	base futures annualisée
	•	cash-and-carry
	•	funding annualisé
	•	indice de vol implicite type DVOL
	•	pricing d’options inverses (réglées en coin)
	•	cash-and-carry avec coûts (marge, financement, risque de plateforme)
Pricing de base en F1.7.
6.8
Risque spécifique
—
grilles semi-quantitatives (à étiqueter comme telles) : contrepartie (proof of reserves, concentration), smart contract (audits, âge, TVL historique), pont et oracle, custody, gouvernance (concentration des votes), réglementaire, liquidité (profondeur du carnet, slippage pour une taille donnée)
Liens : F4.7 (impact), F19 (risque global).
6.9
Indicateurs de marché
	•	flux nets vers / depuis les plateformes
	•	ratio de supply stablecoin (SSR)
	•	flux d’ETF
	•	funding agrégé
	•	liquidations
	•	breadth
	•	corrélation avec actifs risqués
—
—
6.10
Comptabilité et fiscalité
	•	coût d’acquisition FIFO, LIFO, coût moyen pondéré, valeur globale du portefeuille (variante française)
	•	plus-values réalisées et latentes
—
Module paramétré par juridiction, jamais codé en dur.
F6 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F6-P01
Critique
6.1
Prix d’une seule venue peu liquide ; volumes déclarés sans filtrage
Wash trading, manipulation
Agrégation multi-venues, VWAP, filtrage
F6-P02
Élevée
6.1
Annualisation en √252
Marché ouvert 24/7
√365
F6-P03
Élevée
6.2
VaR gaussienne sur crypto
Queues épaisses
ES et EVT (F10.2, F19)
F6-P04
Élevée
6.2
Historiques courts (la plupart des tokens < 5 ans) et ruptures de régime
Estimations instables
INSUFFICIENT_DATA ; intervalles larges
F6-P05
Élevée
6.2
Corrélation crypto / actions supposée stable
Dépend du régime
Corrélation roulante + stress
F6-P06
Élevée
6.3
Comparer des FDV entre tokens aux calendriers d’unlock différents
Dilution future non homogène
Normaliser par les unlocks
F6-P07
Moyenne
6.3
Market cap lu à la lettre
Supply perdue ou verrouillée
Supply effective
F6-P08
Élevée
6.3
Rendement de staking nominal sans déduire l’émission
Rendement réel plus faible
Rendement réel = nominal − dilution
F6-P09
Critique
6.4
Stock-to-Flow utilisé pour une prévision chiffrée
Régression de séries non stationnaires (fallacieuse)
Heuristique ; interdit en prévision
F6-P10
Élevée
6.4
Indicateurs on-chain présentés comme valorisation
Indicateurs de régime
Étiquetage
F6-P11
Élevée
6.4
MVRV, NUPL appliqués à des actifs sans historique long
Cycles insuffisants
Réservé aux actifs à historique long
F6-P12
Critique
6.5
P/E ou DCF classique sans flux attribués au token
Aucun droit sur les flux
Exiger fee switch, rachats ou distribution réels
F6-P13
Élevée
6.5
MC/TVL entre chaînes aux modèles économiques différents
Non comparables
Comparer au sein d’une catégorie
F6-P14
Élevée
6.5
TVL avec double comptage
Surestimation
Correction du double comptage
F6-P15
Élevée
6.5
Revenus avant incitations
Revenus subventionnés par l’émission
Revenu net des incitations
F6-P16
Élevée
6.6
Perte impermanente ignorée dans l’APY d’un LP
Rendement surestimé
P&L LP = frais − IL (LVR)
F6-P17
Élevée
6.6
APR présenté comme APY
Composition omise
Fréquence de composition explicite
F6-P18
Critique
6.6
Health factor sans scénario de gap d’oracle ni cascade
Liquidation immédiate
Simulation de cascade ; marges
F6-P19
Élevée
6.6
Probabilité de dépeg chiffrée comme un modèle
Indicateur, non modèle prédictif
Étiquette « indicateur »
F6-P20
Élevée
6.6
Statut réglementaire des stablecoins et ETF figé
Cadre mouvant (MiCA : transition terminée au 1er juillet 2026 ; GENIUS Act : règles d’application en cours)
Paramètre juridiction daté ; revérification à chaque fiche
F6-P21
Élevée
6.7
Black-Scholes standard pour options inverses ou contrats margés en coin
Payoff non linéaire en devise de marge
Adaptation (F1.7)
F6-P22
Moyenne
6.7
Cash-and-carry sans coûts de marge, financement et risque de plateforme
Rendement net surestimé
Coûts complets
F6-P23
Élevée
6.8
Grilles de risque présentées comme scores quantitatifs
Semi-quantitatif
Étiquetage obligatoire
F6-P24
Élevée
6.10
Régime fiscal codé en dur
Varie selon la juridiction
Module paramétré et versionné
F6 · Hypothèses testables et contrôles
	•	absence de wash trading dominant
	•	stationnarité locale
	•	historique suffisant (la plupart des tokens < 5 ans)
	•	cohérence entre sources de données
F6 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Profil d’un actif numérique
Offre, valorisation, risque, liquidité
F6.1–6.5, F4.7, F19
Analyse d’une position DeFi
Levier, liquidation, perte impermanente, risque de contrat
F6.6, F6.8, F19
F6 · Règles d’attribution et notes
	•	Stablecoins : propriétaire F6.6 ; F16.9 les appelle.
	•	Volatilité OHLC : propriétaire F4.1 ; F6 utilise la base 365.
Famille 7 — Matières premières
F7 · Carte d’identité
Rubrique
Contenu
Rôle
Contrats, courbe à terme et portage, modèles de prix, fondamentaux offre-demande, métaux, énergie, agricole, couverture, positionnement. Non stockable (électricité) et physique (qualité, lieu) imposent des règles spécifiques.
Appelle (amont)
F1.7 (options), F4.1 (vol OHLC), F4.6 (protocole de backtest), F5 (taux réels), F8 (devises), F11 (cointégration), F12.9 (Monte Carlo, LSM), F13.2 (élasticités), F18 (termes de l’échange)
Appelée par (aval)
F6.7 (base crypto), F8.2 (CIP), F19
Propriétaire de
	•	Courbe à terme et coût de portage (7.2)
	•	Contrat continu back-adjusted
	•	Ratio de couverture à variance minimale (7.10)
	•	Spreads énergétiques et agricoles
Contenu
12 sous-domaines · 21 pièges (dont 2 critiques) · 2 moteur(s) N3
F7 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
7.1
Structure et contrats
	•	spécifications de contrat (unité, taille, qualité, lieu de livraison, échéances)
	•	spot vs futures vs physique
	•	calendrier d’expiration
	•	règles de roll
—
—
7.2
Courbe à terme et coût de portage
	•	F = S·e^((r + u − y)T) (u : stockage, y : convenience yield)
	•	convenience yield implicite
	•	base
	•	contango / backwardation
	•	roll yield
	•	spreads calendaires
construction de contrat continu : back-adjusted (Panama) ou ratio-adjusted, selon l’usage
—
7.3
Rendements et indices
—
	•	décomposition du rendement total = spot + roll yield + collatéral (Gorton-Rouwenhorst)
	•	construction d’indices (pondération, calendrier de roll, ER vs TR)
—
7.4
Modèles de prix
—
	•	Schwartz à un facteur (retour à la moyenne)
	•	Gibson-Schwartz (spot + convenience yield)
	•	Schwartz-Smith (court / long terme)
	•	modèles saisonniers
	•	sauts pour l’électricité
	•	effet Samuelson
	•	règle de Hotelling
	•	options : Black-76, asiatiques, spread (Margrabe, Kirk), stockage et swing (LSM, F12.9)
—
7.5
Fondamentaux offre-demande
	•	stock-to-use
	•	couverture en jours
	•	z-score des stocks vs moyenne 5 ans
	•	taux d’utilisation
	•	courbe de coût marginal et prix de breakeven
	•	bilan offre-demande de type WASDE
	•	élasticités-prix de l’offre et de la demande (F13)
	•	modèles de rendement agricole (météo, degrés-jours de croissance)
	•	relation stocks → structure de courbe (Working, Fama-French 1987)
—
7.6
Métaux précieux
	•	ratios or/argent et platine/palladium
	•	lien taux réels (F5), dollar (F8), taux de location
régression de l’or sur taux réels et dollar, avec test de stabilité obligatoire (F11)
Rupture de relation observée ces dernières années.
7.7
Énergie
	•	crack spread (3-2-1)
	•	spark spread = électricité − gaz × heat rate
	•	dark spread
	•	spread Brent-WTI
	•	netback
	•	marge de raffinage
	•	HDD / CDD
	•	taux de remplissage des stockages de gaz
	•	LCOE (actualisation F1) et LCOS
	•	merit order
	•	courbe de durée de charge
	•	capture price des renouvelables
	•	prix du carbone et seuil de fuel switching
—
7.8
Agricole
	•	crush spread (soja)
	•	marge éthanol
	•	base locale (cash − futures)
	•	coût de production
	•	ratios d’élevage
	•	indices de condition des cultures
	•	saisonnalité
effet des politiques de prix (soutien, quotas, restrictions d’exportation)
—
7.9
Métaux industriels
	•	TC / RC des fonderies
	•	coûts C1 et AISC
	•	spread cash-3M
	•	stocks LME / SHFE
	•	primes physiques
	•	proxys de demande chinoise
	•	ratio cuivre / or (heuristique)
—
7.10
Couverture
	•	ratio de couverture à variance minimale h* = ρ·σ_S/σ_F
	•	efficacité de couverture (R²)
	•	risque de base
	•	cross-hedging
	•	couverture en rolling
	•	programmes en couches
	•	collars
	•	swaps
	•	hedge accounting (efficacité IFRS 9)
	•	gestion des appels de marge
—
7.11
Positionnement et facteurs
COT (open interest, positions managed money, z-scores)
facteurs carry (structure par terme), momentum, value (retournement 5 ans), basis-momentum (Boons-Prado)
Protocole F4.6 et corrections F10.5 s’appliquent.
7.12
Macro et logistique
	•	sensibilité aux surprises d’inflation
	•	devises de matières premières (F8)
	•	termes de l’échange (F18)
	•	Baltic Dry Index
	•	fenêtres d’arbitrage géographique
	•	différentiels de qualité
—
—
F7 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F7-P01
Critique
7.2
Contrat continu non ajusté pour un backtest
Les sauts de roll deviennent de faux rendements
Back-adjusted ou ratio-adjusted
F7-P02
Élevée
7.2
Relation de portage appliquée à l’électricité
Non stockable : pas d’arbitrage de portage
Modèles d’anticipations et de saisonnalité
F7-P03
Élevée
7.2
Contango ou backwardation lus comme prévision du spot
La structure par terme n’est pas une prévision
Roll yield comme composante de rendement
F7-P04
Élevée
7.2
Roll sur une échéance peu liquide ou trop proche de l’expiration
Prix peu fiables, risque de livraison
Règle de roll sur contrat liquide
F7-P05
Élevée
7.3
Rendement spot confondu avec le rendement total d’un indice
Roll yield et collatéral omis
Décomposition Gorton-Rouwenhorst
F7-P06
Élevée
7.4
GBM pur pour une matière à retour à la moyenne marqué
La variance diverge
Schwartz / OU
F7-P07
Élevée
7.4
Volatilité constante sur toute la courbe
Effet Samuelson : la vol augmente à l’approche de l’échéance
Structure par terme de volatilité
F7-P08
Moyenne
7.4
Options de stockage ou swing valorisées par moyennes simples
Valeur optionnelle mal capturée
LSM (F12.9)
F7-P09
Élevée
7.5
Stock-to-use comparé entre sources aux définitions différentes
Hétérogène
Définition source dans l’entrée
F7-P10
Élevée
7.6
Relation or / taux réels supposée stable
Rupture récente
Test de stabilité obligatoire (F11.8)
F7-P11
Moyenne
7.6
Ratios or/argent comme signal de valeur
Heuristique
Étiqueter
F7-P12
Élevée
7.7
Crack spread sans ajustement de qualité ni de lieu
Marge de raffinage biaisée
Netback ; ajustements
F7-P13
Élevée
7.7
LCOE comparé entre technologies sans coût système ni intermittence
Biais en faveur du variable
Capture price ; LCOS
F7-P14
Élevée
7.7
Spark spread avec heat rate unique
Varie selon les centrales
Heat rate par centrale
F7-P15
Moyenne
7.9
Ratio cuivre / or comme indicateur macro fiable
Heuristique
Étiqueter
F7-P16
Critique
7.10
Stack-and-roll sans plan de liquidité (cas Metallgesellschaft)
Appels de marge massifs
Plan de liquidité ; programme en couches
F7-P17
Élevée
7.10
Ratio h* estimé sur prix en niveaux
Régression fallacieuse (non-stationnarité)
Rendements ou ECM (F11.6)
F7-P18
Moyenne
7.10
Hedge accounting : efficacité mal documentée
Couverture non éligible
Test d’efficacité IFRS 9 documenté
F7-P19
Élevée
7.11
Facteurs matières sans protocole de backtest
Data snooping
F4.6 + F10.5
F7-P20
Moyenne
7.11
COT utilisé à la date de référence plutôt que de publication
Look-ahead
Date de publication
F7-P21
Moyenne
7.12
Baltic Dry Index lu comme indicateur global du commerce
Spécifique au vrac sec
Contexte
F7 · Hypothèses testables et contrôles
	•	stationnarité des spreads (cointégration, F11)
	•	saisonnalité
	•	stockabilité
	•	liquidité des maturités éloignées
F7 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Analyse d’un marché de matière première
Courbe, fondamentaux, positionnement, valorisation par coût marginal
F7.2, F7.5, F7.11, F11, F13.2
Couverture d’une exposition physique
Ratio de couverture, risque de base, liquidité des appels de marge, hedge accounting
F7.10, F8.7, F19.6
F7 · Règles d’attribution et notes
	•	Longstaff-Schwartz : propriétaire F12.9 ; F7.4 l’appelle.
	•	Courbe à terme et portage : propriétaire F7.2 ; appelée par F6.7 et F8.2.
Famille 8 — Devises et Forex
F8 · Carte d’identité
Rubrique
Contenu
Rôle
Conventions de cotation, forwards et basis, valeur d’équilibre, rendement et risque, stratégies, options FX, couverture, macro et crises de change, microstructure.
Appelle (amont)
F1.5 (rendements), F1.7 (options), F4.1, F4.6, F4.7, F7.2 (portage), F13.2, F14.9 (PPA), F15, F18
Appelée par (aval)
F17.8, F18.10, F19, F9 (couverture de portefeuille)
Propriétaire de
	•	Conventions FX et fixings
	•	CIP et basis
	•	Garman-Kohlhagen et surface de vol FX
	•	Ratios de couverture de change
Contenu
9 sous-domaines · 19 pièges (dont 1 critiques) · 2 moteur(s) N3
F8 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
8.1
Conventions
	•	paires, base / cotée, pips
	•	cross rates et triangulation
	•	bid / ask
	•	date de valeur (T+2, exceptions comme USD/CAD)
	•	fixings (WM/Refinitiv, BCE)
	•	distinction onshore / NDF
—
Tout taux converti porte sa source et son horodatage.
8.2
Forwards et basis
	•	parité couverte des taux (CIP)
	•	points de terme
	•	FX swap
	•	NDF
	•	prime ou décote de change à terme annualisée
cross-currency swap et basis (écart à la CIP depuis 2008)
—
8.3
Valeur d’équilibre
	•	PPA absolue et relative (EKS, Geary-Khamis : propriété F14.9)
	•	NEER et REER (pondérations commerciales, déflateurs CPI ou coûts salariaux unitaires)
	•	différentiel de taux réels
	•	BEER, FEER
	•	modèle monétaire
	•	Dornbusch (overshooting)
	•	Balassa-Samuelson
	•	régressions de fair value (compte courant, NIIP, termes de l’échange)
La PPA converge lentement (demi-vie 3 à 5 ans, puzzle de Rogoff). La parité non couverte (UIP) est rejetée empiriquement : jamais une prévision.
8.4
Rendement et risque
	•	rendement en devise de base (F1.5)
	•	volatilité réalisée et implicite
	•	carry-to-vol
	•	facteurs (dollar, carry : Lustig-Roussanov-Verdelhan)
	•	comportement refuge
—
—
8.5
Stratégies
—
	•	carry
	•	momentum
	•	value (REER)
Coûts bid/ask et roll obligatoires ; risque de krach du carry (asymétrie négative) à documenter ; protocole F4.6.
8.6
Options FX
	•	Garman-Kohlhagen
	•	conventions de delta (spot, forward, ajusté de la prime)
	•	ATM delta-neutre
	•	cotation en volatilité (ATM, risk reversal 25Δ, butterfly 25Δ, market vs smile strangle)
	•	construction de surface (vanna-volga, SABR)
	•	barrières (knock-in/out, one-touch, double-no-touch)
	•	quanto
—
8.7
Couverture
	•	exposition transactionnelle, de conversion, économique
	•	ratio de couverture à variance minimale
	•	coût de couverture (différentiel de taux + basis)
	•	décomposition du rendement couvert = rendement local + prime de terme
	•	ratio de couverture optimal d’un portefeuille international (corrélation actif-devise)
	•	couverture en couches
	•	netting
	•	efficacité IFRS 9
La couverture n’est jamais « gratuite ».
8.8
Macro et crises de change
	•	adéquation des réserves (ARA du FMI, règle Greenspan-Guidotti)
	•	pass-through vers l’inflation (F15)
	•	conditions de Marshall-Lerner et courbe en J (propriété F13.2)
	•	classification des régimes de change (Reinhart-Rogoff)
	•	indice de pression sur le marché des changes (Girton-Roper)
	•	signaux d’alerte (Kaminsky-Reinhart)
	•	probabilité de dévaluation implicite des forwards
	•	trilemme de Mundell
—
8.9
Microstructure et exécution
	•	spread effectif
	•	order flow (Evans-Lyons)
	•	impact des fixings
	•	détection d’arbitrage triangulaire
—
Lien F4.7 pour l’exécution.
F8 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F8-P01
Élevée
8.1
Cotation directe / indirecte confondue (base vs cotée)
Valeur inversée
Convention de paire dans l’entrée
F8-P02
Élevée
8.1
Fixing, spot et mid non distingués ; fuseaux horaires
Écarts de prix
Source et horodatage
F8-P03
Moyenne
8.1
Date de valeur T+1 / T+2 selon la paire
Forwards et intérêts faux
Calendrier par paire
F8-P04
Élevée
8.2
CIP comme égalité exacte sans basis
Écart persistant depuis 2008
Intégrer le basis
F8-P05
Critique
8.3
UIP utilisée comme prévision
Rejetée empiriquement (forward premium puzzle, régression de Fama)
Interdite comme prévision
F8-P06
Élevée
8.3
PPA comme signal court terme
Demi-vie 3 à 5 ans
Horizon long uniquement
F8-P07
Élevée
8.3
REER avec pondérations ou déflateurs inadaptés
Valeur d’équilibre faussée
Choix documenté ; sensibilité
F8-P08
Élevée
8.4
Rendement en devise additionné au rendement local
Terme croisé
Composition (F1.5)
F8-P09
Élevée
8.5
Carry sans mesure du risque de krach
Rendement apparent, asymétrie négative
Mesures de queue ; drawdown
F8-P10
Élevée
8.5
Stratégies FX sans bid/ask ni roll
Alpha brut illusoire
Coûts obligatoires
F8-P11
Élevée
8.6
Black-Scholes à volatilité plate pour des barrières
Le smile change le prix
Vanna-volga ou modèles à vol locale / stochastique
F8-P12
Élevée
8.6
Delta spot / forward / ajusté de la prime confondus
Strikes ATM faux
Convention explicite
F8-P13
Moyenne
8.6
Market strangle vs smile strangle confondus
Surface fausse
Convention explicite
F8-P14
Élevée
8.7
Couverture 100 % systématique sans examiner la corrélation actif-devise
Peut augmenter le risque
Ratio optimal
F8-P15
Élevée
8.7
Coût de couverture supposé nul
Différentiel de taux + basis
Coût explicite
F8-P16
Moyenne
8.7
Couverture dynamique sans coûts de rebalancement
Coûts omis
Intégrer
F8-P17
Élevée
8.8
Métrique ARA appliquée sans tenir compte du régime de change
Calibrée par régime
Régime dans l’entrée
F8-P18
Élevée
8.8
Indice de pression de change lu comme probabilité de crise
Indicateur seulement
Étiquette
F8-P19
Moyenne
8.9
Order flow sur données non représentatives
Biais d’échantillon
Documenter la source
F8 · Hypothèses testables et contrôles
	•	convertibilité
	•	stabilité des relations macro
	•	régime de change en vigueur
	•	liquidité de la paire
	•	cohérence des fuseaux horaires
F8 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Analyse d’une paire
Valeur d’équilibre, carry, positionnement, volatilité
F8.2–8.5, F13.2, F14.9
Risque de change d’un portefeuille ou d’une entreprise
Exposition, couverture, coût
F8.7, F9, F18.10, F19
F8 · Règles d’attribution et notes
	•	Marshall-Lerner : propriétaire F13.2 ; F8.8 l’appelle.
	•	PPA : propriétaire F14.9 ; F8.3 l’appelle.
Famille 9 — Portefeuille et allocation d’actifs
F9 · Carte d’identité
Rubrique
Contenu
Rôle
Mesure du portefeuille, estimation des intrants, théorie moderne et alternatives, allocation stratégique et tactique, performance et attribution, rebalancement, dépendance, dimensionnement, patrimoine global, actifs privés.
Appelle (amont)
F1.5, F4.7, F10.2 / F10.8, F11.4 (DCC), F12.9 / F12.10, F13.3 (utilité), F19 (drawdown, CVaR), F20 (solveurs)
Appelée par (aval)
F3 (CAPM), F4, F6, F8, F19 (contributions)
Propriétaire de
	•	CAPM, SML, CML
	•	Sharpe, Treynor, alpha de Jensen, information ratio, tracking error (9.6)
	•	Contributions à la variance
	•	Formulations d’optimisation de portefeuille
	•	Attribution de performance
Contenu
11 sous-domaines · 28 pièges (dont 2 critiques) · 3 moteur(s) N3
F9 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
9.1
Mesure du portefeuille
	•	rendement et variance
	•	contributions au risque (marginale, par composante, en %)
	•	ratio de diversification
	•	nombre effectif de paris (entropie, Meucci)
	•	HHI
	•	bêta
	•	rebalancing bonus ≈ ½(Σ wᵢσᵢ² − σₚ²)
—
F9.1 garde les contributions à la variance ; F19.5 y ajoute VaR / ES par Euler.
9.2
Estimation des intrants
covariance : échantillon, shrinkage (Ledoit-Wolf, OAS), modèles à facteurs, denoising par théorie des matrices aléatoires (Marchenko-Pastur), EWMA et DCC (F11), estimateurs robustes
rendements attendus : à l’équilibre par optimisation inverse, building-block (rendement courant + croissance + variation de valorisation), prime de facteurs, hypothèses de marché type CMA, Black-Litterman
Contrôles : conditionnement, semi-définie positive (Higham), ratio N actifs / T observations.
9.3
Théorie moderne
—
	•	Markowitz (frontière, variance minimale, tangent)
	•	séparation de Tobin
	•	CML, SML
	•	CAPM (outil propriétaire ici)
	•	contraintes (long-only, bornes, turnover, cardinalité, secteurs)
—
9.4
Méthodes d’optimisation alternatives
—
	•	Black-Litterman (vues, confiance à la Idzorek)
	•	resampled efficiency (Michaud)
	•	optimisation robuste
	•	variance minimale
	•	diversification maximale (Choueifaty)
	•	risk parity / ERC
	•	budgeting de risque
	•	HRP, HERC, NCO (López de Prado)
	•	mean-CVaR (Rockafellar-Uryasev)
	•	min-CDaR
	•	1/N (benchmark obligatoire, DeMiguel et al.)
	•	inverse-volatilité
	•	volatility targeting
	•	critère de Kelly (fractionnel)
	•	problème de Merton w* = (μ − r)/(γσ²)
	•	optimisation sous tracking error (enhanced indexing)
Règle : un moteur compare toujours au moins une méthode structurelle (1/N, risk parity) à une méthode d’optimisation.
9.5
Allocation stratégique, tactique, dynamique
—
	•	SAA par profil objectif-horizon-contraintes (IPS)
	•	TAA avec budget de risque tactique
	•	glide path
	•	CPPI et TIPP
	•	buy-and-hold / constant-mix / convexe
	•	core-satellite
	•	60/40
	•	LDI (taux de couverture, surplus)
	•	ALM retraite et assurance
	•	goal-based investing (probabilité de succès via F12)
	•	décumulation : règle des 4 % (Bengen), Guyton-Klinger, retrait variable (VPW), risque de séquence
Les résultats sont des probabilités, pas des garanties.
9.6
Performance et attribution
Sharpe, Sortino, Treynor, alpha de Jensen, information ratio, Calmar, Omega, M², tracking error, active share, up/down capture
	•	Sharpe fiabilisé : correction d’autocorrélation (Lo 2002), Probabilistic Sharpe, test d’égalité (Jobson-Korkie / Memmel), longueur minimale d’historique
	•	attribution : Brinson-Hood-Beebower, Brinson-Fachler, chaînage multi-périodes (Carino, Menchero, GRAP, Frongello), attribution en devise (Karnosky-Singer), attribution factorielle (analyse de style, positions)
Contrôle : la somme des effets doit égaler la surperformance. Deflated Sharpe en F10.5.
9.7
Rebalancement et coûts
—
	•	calendaire, par seuil, optimal (Leland, Donohue-Yip)
	•	tax-aware
	•	modèle de coûts (linéaire, quadratique, impact)
	•	tax-loss harvesting (règles à paramétrer)
	•	localisation des actifs par enveloppe fiscale
—
9.8
Diversification et dépendance
	•	corrélations conditionnelles et de stress
	•	dépendance de queue
	•	absorption ratio (Kritzman)
	•	changements de signe de la corrélation actions-obligations
—
—
9.9
Gestion du risque et dimensionnement
	•	risk budgeting
	•	volatility targeting
	•	taille de position (Kelly, fixed-fractional, vol-target)
	•	limites de concentration
	•	plafonds de liquidité (F4.7)
	•	dérive des ETF à levier journalier (volatility drag)
	•	coût-bénéfice d’une couverture de queue
	•	contraintes réglementaires paramétrables (règle 5/10/40 des OPCVM, à vérifier)
	•	indicateurs ESG (WACI, exclusions)
—
—
9.10
Patrimoine global (particuliers)
—
	•	capital humain (valeur actualisée des revenus futurs)
	•	appariement actif-passif du patrimoine
	•	besoin de liquidité
Distinguer tolérance (psychométrique), capacité (financière) et besoin (objectif) ; la plus contraignante borne l’allocation.
9.11
Actifs privés et alternatifs
—
	•	désmoothing des rendements (Geltner, Getmansky-Lo-Makarov)
	•	TVPI / DPI / RVPI
	•	PME (Kaplan-Schoar, Long-Nickels)
	•	pacing des engagements (Takahashi-Alexander)
	•	budget de liquidité
	•	courbe en J
—
F9 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F9-P01
Critique
9.2
Moyenne historique des rendements comme intrant brut d’optimisation
L’optimiseur amplifie l’erreur d’estimation
Black-Litterman, équilibre, shrinkage, optimisation robuste
F9-P02
Critique
9.2
Covariance d’échantillon quand N est proche de T
Matrice quasi singulière, poids extrêmes
Shrinkage, RMT ; contrôle du ratio N/T
F9-P03
Élevée
9.2
Matrice non semi-définie positive
Optimiseur invalide
Correction de Higham
F9-P04
Élevée
9.3
Mean-variance sans contraintes ni robustification
Portefeuilles concentrés et instables
Contraintes ; resampling
F9-P05
Élevée
9.3
Mean-variance sur payoffs non linéaires ou queues lourdes
La variance ne capte pas le risque
Mean-CVaR
F9-P06
Moyenne
9.3
CAPM pris pour une vérité empirique
Faible pouvoir explicatif
Contexte ; modèles multifactoriels
F9-P07
Élevée
9.4
Aucune comparaison à 1/N
Les optimiseurs sont souvent battus hors échantillon
1/N obligatoire
F9-P08
Élevée
9.4
Black-Litterman avec vues sans confiance cohérente
Vues dominantes
Confiance (Idzorek) ; sensibilité aux vues
F9-P09
Élevée
9.4
Kelly plein
Drawdowns extrêmes, erreur d’estimation
Kelly fractionnel
F9-P10
Élevée
9.4
Risk parity avec levier sans coût de financement ni risque de taux
Performance surestimée
Coût de levier explicite
F9-P11
Moyenne
9.4
HRP / NCO sans test de stabilité du clustering
Arbres instables
Étude de sensibilité
F9-P12
Élevée
9.5
Règle des 4 % comme garantie
Dépend de la séquence, de l’horizon et du pays
Probabilités par Monte Carlo
F9-P13
Élevée
9.5
Projection de retraite avec rendements normaux i.i.d.
Sous-estime queues et séquences
Bootstrap par blocs ; régimes
F9-P14
Moyenne
9.5
CPPI sans gap risk
Multiplicateur trop élevé
Test de gap
F9-P15
Élevée
9.6
Sharpe annualisé de stratégies lissées ou autocorrélées
Surestimé (Lo 2002)
Correction ; Probabilistic Sharpe
F9-P16
Élevée
9.6
Comparer deux Sharpe sans test
Différence non significative
Jobson-Korkie / Memmel
F9-P17
Moyenne
9.6
Sortino / Omega avec seuil non précisé
Non comparables
MAR dans l’entrée
F9-P18
Élevée
9.6
Attribution multi-périodes sans chaînage
Effets non additifs
Carino, Menchero ; contrôle de la somme
F9-P19
Élevée
9.6
Benchmark inadapté
Attribution trompeuse
Benchmark documenté
F9-P20
Élevée
9.7
Rebalancement sans coûts ni fiscalité
Alpha brut
Modèle de coûts
F9-P21
Moyenne
9.7
Tax-loss harvesting hors règles locales
Non conforme
Paramétrage par juridiction
F9-P22
Élevée
9.8
Corrélation moyenne historique comme garantie en crise
Les corrélations montent en stress
Corrélations de stress, dépendance de queue
F9-P23
Élevée
9.8
Corrélation actions-obligations supposée négative
Le signe change selon le régime d’inflation
Corrélation conditionnelle
F9-P24
Élevée
9.9
ETF à levier journalier détenus longtemps
Volatility drag
Simulation de dérive
F9-P25
Moyenne
9.9
Règle 5/10/40 appliquée sans vérifier la version
À vérifier à la source
Paramétrage versionné
F9-P26
Élevée
9.10
Tolérance, capacité et besoin confondus
Allocation inadaptée
Trois mesures ; la plus contraignante borne
F9-P27
Élevée
9.11
Volatilité brute du private equity ou de l’immobilier non coté
Artificiellement basse (lissage)
Désmoothing
F9-P28
Moyenne
9.11
TVPI / TRI comparés aux indices cotés sans PME
Non comparables
PME (Kaplan-Schoar)
F9 · Hypothèses testables et contrôles
	•	stabilité de la covariance (test sur sous-périodes)
	•	N/T
	•	normalité ou queues
	•	absence de rendements lissés
	•	liquidité suffisante pour appliquer l’allocation
F9 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Construction de portefeuille
Plusieurs optimiseurs, comparaison et sensibilité, écarts exposés
F9.2–9.4, F10.8, F11.4, F20
Analyse d’un portefeuille existant
Risque, performance, attribution, diversification
F9.1, F9.6, F9.8, F19
Planification retraite ou objectif
Monte Carlo, probabilité de succès
F9.5, F12.9, F12.10
F9 · Règles d’attribution et notes
	•	CAPM : propriétaire F9.3 ; appelé par F3 et F4.
	•	Utilité (CRRA, CARA) : propriétaire F13.3 ; appelée par F9.
	•	Doublon interne à trancher : Black-Litterman apparaît en 9.2 et 9.4.
Famille 10 — Statistiques et probabilités
F10 · Carte d’identité
Rubrique
Contenu
Rôle
Données i.i.d. et en coupe, boîte à outils générale. F10 héberge le registre des tests de préconditions qui alimente l’étape 3 du routage : le choix d’une méthode ne repose jamais sur un test écrit à la main dans chaque famille. La dépendance temporelle relève de F11.
Appelle (amont)
F11 (stationnarité), F20 (convexité, solveurs)
Appelée par (aval)
Toutes les familles (registre de préconditions) ; F3, F4, F7, F8 (régression, bêta) ; F5, F19, F9.8 (copules, EVT) ; F4.6, F7.11, F8.5, F9 (corrections de tests multiples)
Propriétaire de
	•	Registre des tests de préconditions (10.4)
	•	Copules et théorie des valeurs extrêmes (10.2)
	•	Corrections de tests multiples, Deflated Sharpe, PBO (10.5)
	•	Régression et bêta (10.6)
	•	Qualité des données et point-in-time (10.10)
Contenu
12 sous-domaines · 40 pièges (dont 8 critiques) · 3 moteur(s) N3
F10 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
10.1
Statistique descriptive
	•	moyenne, médiane, moyennes tronquée et winsorisée
	•	variance, MAD, IQR
	•	asymétrie, kurtosis excédentaire
	•	quantiles (convention Hyndman-Fan à figer)
	•	z-score classique et robuste
	•	binning (Freedman-Diaconis), KDE
	•	statistiques roulantes et expansives sans look-ahead
	•	corrélations : Pearson, Spearman, Kendall, distance correlation, corrélation partielle
—
—
10.2
Probabilités et distributions
	•	normale, log-normale, Student-t et t asymétrique, Laplace, stable, GED, NIG, variance-gamma, Poisson, binomiale, exponentielle, Weibull, Gamma, Beta, Pareto, GPD, GEV, mélanges
	•	PDF, CDF, quantile, fonction caractéristique
	•	Bayes, espérance conditionnelle, inégalités (Markov, Chebyshev, Jensen)
	•	probabilité de ruine
	•	chaînes de Markov
	•	processus de Poisson et de Hawkes
	•	copules (propriétaire ici ; utilisées par F5 et F19) : gaussienne, Student, Clayton, Gumbel, Frank, vines, coefficients de dépendance de queue
	•	théorie des valeurs extrêmes (propriétaire ici) : block maxima, POT / GPD, estimateur de Hill, mean excess plot
Le théorème central limite est trompeur quand la variance est infinie ou quasi infinie.
10.3
Estimation et intervalles
—
	•	maximum de vraisemblance, méthode des moments, GMM, EM
	•	estimateurs robustes (Huber, MCD)
	•	shrinkage (James-Stein, Ledoit-Wolf)
	•	méthode delta
	•	intervalles : Wald, vraisemblance profilée, bootstrap BCa, Wilson et Clopper-Pearson, erreurs-types HAC (Newey-West), cluster-robust
	•	block bootstrap, stationary bootstrap (Politis-Romano)
—
10.4
Tests d’hypothèses
	•	moyenne, variance, proportions, indépendance : t (Student, Welch, apparié), z, F, χ², ANOVA, Kruskal-Wallis, Mann-Whitney, Wilcoxon, Levene, Bartlett
	•	normalité : Jarque-Bera, Shapiro-Wilk, Anderson-Darling, Kolmogorov-Smirnov (Lilliefors), D’Agostino
	•	séries et prévision : Ljung-Box, Durbin-Watson, Breusch-Godfrey, variance ratio de Lo-MacKinlay, BDS, Diebold-Mariano, tests de permutation, LR / Wald / LM
	•	règle de sélection du test (arbre déterministe) : type de variable → nombre de groupes → appariement → normalité et taille → test retenu, repli non paramétrique
	•	rapport avec taille d’effet, puissance et taille d’échantillon
Registre des préconditions alimentant l’étape 3 du routage.
10.5
Comparaisons multiples et anti-surapprentissage
—
	•	Bonferroni, Holm, Šidák
	•	Benjamini-Hochberg et Yekutieli (FDR)
	•	Romano-Wolf
	•	White Reality Check, Hansen SPA
	•	Model Confidence Set
	•	Deflated Sharpe Ratio
	•	Probability of Backtest Overfitting (CSCV)
	•	seuil t > 3 pour les nouveaux facteurs (Harvey-Liu-Zhu)
Obligatoire pour tout signal, facteur ou stratégie issu d’une exploration (F4.6, F7.11, F8.5, F9).
10.6
Régression et inférence causale
—
	•	linéaire : OLS et Gauss-Markov, R² ajusté, VIF, diagnostics (Breusch-Pagan, White, RESET, Cook, levier), erreurs robustes HC0-HC3, WLS, GLS, Ridge, Lasso, Elastic Net, PCR / PLS, régression quantile, régressions robustes (Huber, Theil-Sen)
	•	non linéaire et panel : logit, probit, GLM, GAM, splines, Fama-MacBeth, effets fixes et aléatoires (Hausman)
	•	causalité : variables instrumentales (2SLS, Stock-Yogo, Sargan / Hansen), différence de différences, discontinuité de régression, propensity score
	•	validation : AIC / BIC, validation croisée, purged k-fold avec embargo, walk-forward
Liens F13 et F17 pour l’évaluation de politiques.
10.7
Inférence bayésienne
—
	•	conjugués (Beta-binomial, Normal-Normal)
	•	MCMC (Metropolis-Hastings, Gibbs, HMC / NUTS)
	•	intervalles de crédibilité
	•	facteur de Bayes
	•	modèles hiérarchiques
	•	Bayes empirique
Contrôles : R-hat, taille d’échantillon effective, sensibilité à la prior. Liens F9 (Black-Litterman), F11 (BVAR).
10.8
Analyse multivariée
	•	Cholesky, SVD, valeurs propres, conditionnement
	•	plus proche matrice semi-définie positive (Higham)
	•	ACP (Kaiser, scree, analyse parallèle, Marchenko-Pastur)
	•	analyse factorielle, ICA
	•	clustering (k-means, hiérarchique, DBSCAN, GMM)
	•	distance de Mahalanobis
	•	détection d’anomalies (LOF, Isolation Forest, MCD)
	•	graphes de corrélation (MST de Mantegna, distance √(2(1−ρ)))
—
10.9
Apprentissage supervisé (périmètre à valider)
—
	•	arbres, random forest, gradient boosting, SVM, k-NN, réseaux de neurones, régularisation
	•	métriques : MSE, MAE, MASE, R² hors échantillon (Campbell-Thompson), précision / rappel, F1, AUC, Gini / KS, Brier, log-loss, calibration (Platt, isotonique)
	•	interprétabilité : SHAP (Shapley en F13.6), permutation importance
Baseline naïve obligatoire, purged CV, contrôle des fuites de données.
10.10
Qualité des données
	•	outliers (z robuste, IQR, Hampel, Grubbs)
	•	winsorisation
	•	données manquantes (MCAR / MAR / MNAR, imputation, MICE)
	•	transformations (log, Box-Cox, Yeo-Johnson, rang)
	•	rebasage
	•	alignement de fréquences
	•	données point-in-time vs révisées
—
Jamais de comblement silencieux : tout traitement dans checks et warnings. Biais de survie, look-ahead, sélection et publication = contrôles standard.
10.11
Reproductibilité
	•	gestion des graines et générateurs (PCG64)
	•	journalisation des versions et des paramètres
	•	génération de variables aléatoires (inversion, Box-Muller, acceptation-rejet)
—
Monte Carlo et réduction de variance en F12.9.
10.12
Probabilités et information appliquées
	•	probabilité d’atteindre un seuil (premier passage sous GBM)
	•	distribution du rendement composé selon l’horizon
	•	entropie, divergence de Kullback-Leibler, information mutuelle, distance de Wasserstein
	•	PSI (dérive de modèle)
	•	exposant de Hurst
	•	loi de Benford (dépistage, F2.9)
	•	exposant de loi de puissance par maximum de vraisemblance (Clauset et al.)
—
—
F10 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F10-P01
Élevée
10.1
Pearson sur relation non linéaire ou avec outliers
Mesure linéaire, sensible aux valeurs extrêmes
Spearman, Kendall, distance correlation
F10-P02
Moyenne
10.1
Moyenne seule sur distribution asymétrique
Non représentative
Médiane, quantiles
F10-P03
Élevée
10.1
Convention de quantile non précisée
Résultats différents d’un outil à l’autre
Convention Hyndman-Fan figée dans la trace
F10-P04
Critique
10.1
Z-scores ou statistiques roulantes calculés sur l’échantillon entier
Look-ahead
Fenêtres expansives ou roulantes causales
F10-P05
Élevée
10.2
TCL invoqué avec variance infinie ou quasi infinie
Convergence très lente
Lois stables ; bootstrap ; EVT
F10-P06
Élevée
10.2
Estimateur de Hill avec seuil mal choisi
Biais
Mean excess plot ; stabilité du seuil
F10-P07
Moyenne
10.2
Copule gaussienne par habitude
Aucune dépendance de queue
Comparer par critère et test
F10-P08
Élevée
10.3
Wald pour proportions proches de 0 ou 1
Couverture mauvaise
Wilson, Clopper-Pearson
F10-P09
Critique
10.3
Bootstrap i.i.d. sur séries dépendantes
Détruit la dépendance
Block ou stationary bootstrap
F10-P10
Élevée
10.3
Erreurs-types non robustes (autocorrélation, hétéroscédasticité)
Tests invalides
HAC, cluster-robust
F10-P11
Moyenne
10.3
HAC avec troncature arbitraire
Biais des erreurs-types
Règle de troncature documentée
F10-P12
Élevée
10.4
p-value seule
Significatif ≠ important
Taille d’effet + puissance
F10-P13
Élevée
10.4
Test paramétrique sur petits échantillons non normaux
Invalide
Arbre de sélection ; repli non paramétrique
F10-P14
Moyenne
10.4
Test de normalité sur très grand échantillon
Rejette quasi toujours
QQ-plot ; taille d’effet
F10-P15
Moyenne
10.4
Diebold-Mariano en petit échantillon sans correction
Taille de test déformée
Correction Harvey-Leybourne-Newbold
F10-P16
Critique
10.5
Aucune correction des comparaisons multiples
Faux positifs
Holm, BH, Deflated Sharpe
F10-P17
Élevée
10.5
Seuil t = 2 pour de nouveaux facteurs
Trop laxiste
t > 3 (Harvey-Liu-Zhu)
F10-P18
Élevée
10.5
Deflated Sharpe sans compter les essais réalisés
Nombre de tests sous-estimé
Journal d’essais (nombre de trials)
F10-P19
Critique
10.6
OLS sur séries non stationnaires
Régression fallacieuse
Tests F11.2 ; cointégration ou différences
F10-P20
Critique
10.6
Corrélation interprétée comme causalité
Variables omises, causalité inverse
Stratégie d’identification explicite
F10-P21
Élevée
10.6
Stepwise sans validation hors échantillon
Surapprentissage
Validation croisée purgée
F10-P22
Élevée
10.6
Instruments faibles jugés par F > 10 seul
Règle usuelle insuffisante pour l’inférence
Stock-Yogo, tests robustes (Anderson-Rubin)
F10-P23
Élevée
10.6
Validation croisée aléatoire sur séries financières
Fuite d’information
Purged k-fold + embargo ; walk-forward
F10-P24
Moyenne
10.6
Coefficients interprétés individuellement malgré multicolinéarité
VIF élevé
VIF ; Ridge ; groupes de variables
F10-P25
Élevée
10.7
MCMC sans diagnostics de convergence
Échantillon non représentatif
R-hat, ESS
F10-P26
Moyenne
10.7
Prior informative non justifiée ni testée
Résultat = prior
Sensibilité à la prior
F10-P27
Élevée
10.8
ACP sur variables non standardisées
Dominée par l’échelle
Standardiser
F10-P28
Moyenne
10.8
Nombre de composantes arbitraire
Bruit retenu
Analyse parallèle, Marchenko-Pastur
F10-P29
Élevée
10.9
Modèle complexe sur petit échantillon financier bruité sans baseline
Surapprentissage
Baseline obligatoire ; purged CV
F10-P30
Critique
10.9
Fuite de données (features futures, normalisation globale)
Performance irréaliste
Pipeline causal
F10-P31
Moyenne
10.9
AUC sur classes très déséquilibrées
Trompeur
PR-AUC ; calibration
F10-P32
Critique
10.10
Comblement silencieux des valeurs manquantes
Biais invisible
Journal ; refuser ou dégrader explicitement
F10-P33
Élevée
10.10
Valeur manquante traitée comme zéro
Distorsion
Distinguer NA et 0
F10-P34
Critique
10.10
Données révisées pour simuler le passé
Look-ahead
Point-in-time, vintages
F10-P35
Élevée
10.10
Biais de survie (univers actuel)
Surperformance factice
Univers historique incluant les radiés
F10-P36
Moyenne
10.10
Winsorisation sur l’échantillon entier
Look-ahead
Seuils causaux
F10-P37
Élevée
10.11
Résultats stochastiques sans graine ni version
Non reproductible
Graine, version, paramètres journalisés
F10-P38
Moyenne
10.12
Hurst sur petits échantillons sans correction
Biais fort
Correction du biais
F10-P39
Élevée
10.12
Loi de puissance estimée par OLS log-log
Estimateur biaisé
MLE (Clauset et al.)
F10-P40
Élevée
10.12
Benford comme preuve
Dépistage seulement
Étiqueter
F10 · Hypothèses testables et contrôles
	•	indépendance
	•	normalité
	•	homoscédasticité
	•	taille d’échantillon
	•	absence de biais de sélection (F10 est le lieu où ces tests sont définis une seule fois)
F10 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Diagnostic statistique d’un jeu de données
Qualité, distribution, outliers, tests ; renvoi vers F11 pour la stationnarité
F10.1, F10.4, F10.10, F11.2
Validation anti-surapprentissage d’un signal ou modèle
CV purgée, corrections multiples, Deflated Sharpe, PBO
F10.5, F10.6, F9.6
Test guidé
Choix automatique du bon test selon les données, avec justification
F10.4
F10 · Règles d’attribution et notes
	•	Copules et EVT : propriétaire F10.2 (application en F19).
	•	Test de Diebold-Mariano : F10.4. Clark-West, Giacomini-White, encompassing : F11.10. Model Confidence Set : F10.5.
	•	Régression et bêta : propriétaire F10.6 / F11.
	•	Valeur de Shapley : propriétaire F13.6 ; appelée par SHAP (F10.9).
Famille 11 — Économétrie et séries temporelles
F11 · Carte d’identité
Rubrique
Contenu
Rôle
Traite la dépendance temporelle. F11 estime et diagnostique, F12 prévoit. Ouvre le pipeline de qualification d’une série (11.14), qui alimente le routage de F4, F7, F8, F12 et F15.
Appelle (amont)
F10 (tests, bootstrap, HAC, régression)
Appelée par (aval)
F4.6, F7, F8, F9.2 (DCC), F12, F15 (output gap, r*, NAIRU), F5.3, F17, F19
Propriétaire de
	•	Pipeline de qualification de série (11.14)
	•	GARCH, DCC, HAR, EWMA (11.4)
	•	Cointégration, ECM, ARDL (11.6)
	•	Kalman, filtre HP (11.7)
	•	Régimes et ruptures (11.8)
	•	Évaluation de modèles de séries (11.10)
Contenu
14 sous-domaines · 34 pièges (dont 3 critiques) · 3 moteur(s) N3
F11 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
11.1
Préparation des séries
	•	transformations (log, différence, différence saisonnière)
	•	décomposition (classique, STL, X-13ARIMA-SEATS)
	•	correction des jours ouvrables
	•	alignement de calendriers
	•	désagrégation temporelle (Chow-Lin, Denton)
	•	détection d’outliers de séries (additif, changement de niveau, Chen-Liu)
	•	gestion des vintages (données en temps réel vs révisées, F10.10)
—
11.2
Stationnarité et racines unitaires
	•	ADF, Phillips-Perron, KPSS, DF-GLS (Elliott-Rothenberg-Stock), Zivot-Andrews, Lee-Strazicich (ruptures)
	•	racine unitaire en panel (LLC, IPS, Maddala-Wu)
	•	lecture conjointe ADF + KPSS (matrice 2×2 : stationnaire, racine unitaire, ambigu, ruptures suspectées)
	•	choix des termes déterministes (stratégie de Dolado et al.)
Un test seul ne conclut jamais.
11.3
Modèles univariés
—
	•	AR, MA, ARMA, ARIMA, SARIMA, ARIMAX
	•	fonctions de transfert, analyse d’intervention
	•	ARFIMA (mémoire longue, estimateur GPH)
	•	méthode Box-Jenkins (ACF / PACF), AIC / BIC / HQ
Contrôles : racines hors du cercle unité, inversibilité, résidus (Ljung-Box, ARCH-LM, normalité), absence de sur-différenciation.
11.4
Volatilité
	•	EWMA (RiskMetrics)
	•	variance réalisée, bipower variation, realized kernel (bruit de microstructure)
	•	univarié : ARCH, GARCH(1,1), EGARCH, GJR, APARCH, IGARCH, GARCH-M, FIGARCH, lois conditionnelles (t, skew-t, GED), HAR-RV (Corsi), GARCH-MIDAS, volatilité stochastique
	•	multivarié : CCC, DCC (Engle), BEKK, O-GARCH, covariance réalisée
Contrôles : α + β < 1 (sauf IGARCH assumé), demi-vie = ln(0,5)/ln(α + β), absence d’ARCH résiduel, backtest de VaR (F19).
11.5
Modèles multivariés stationnaires
—
	•	VAR(p) (ordre, stabilité des racines)
	•	causalité de Granger et Toda-Yamamoto
	•	IRF, FEVD, décomposition historique
	•	identification structurelle : Cholesky, restrictions de long terme (Blanchard-Quah), signes (Uhlig, Rubio-Ramírez-Waggoner-Zha), proxy-SVAR, haute fréquence, méthode narrative
	•	BVAR (prior de Minnesota, Giannone-Lenza-Primiceri), FAVAR, modèles à facteurs dynamiques, TVP-VAR, VAR à seuil et à régimes, GVAR, panel VAR
	•	projections locales (Jordà)
—
11.6
Cointégration et correction d’erreur
—
	•	Engle-Granger, Phillips-Ouliaris
	•	Johansen (trace, valeur propre maximale, cas déterministe)
	•	ARDL bounds test (Pesaran-Shin-Smith)
	•	VECM, exogénéité faible, restrictions sur β
	•	Gregory-Hansen (rupture)
	•	cointégration à seuil (TAR, M-TAR)
	•	paires : ratio de couverture (OLS, TLS, Kalman), spread, z-score, Ornstein-Uhlenbeck, demi-vie
La cointégration est instable hors échantillon : test glissant obligatoire (F4.6).
11.7
Espace d’état, filtres et cycles
—
	•	filtre et lisseur de Kalman
	•	composantes inobservables (niveau local, tendance locale, structurel de Harvey)
	•	bêta dynamique
	•	filtre HP (λ = 1 600 trimestriel, 6,25 annuel, 129 600 mensuel ; correction de Ravn-Uhlig)
	•	Baxter-King, Christiano-Fitzgerald, Beveridge-Nelson
	•	filtre de Hamilton (2018)
Moteur partagé : output gap, r* (Holston-Laubach-Williams), NAIRU variable (appels depuis F15, F5, F17).
11.8
Régimes et ruptures
—
	•	Markov-switching (Hamilton)
	•	TAR, SETAR, STAR
	•	HMM sur actifs
	•	ruptures : Chow, CUSUM, CUSUM-SQ, Quandt-Andrews (sup-F), Bai-Perron, Hansen
	•	détection en ligne : CUSUM, Page-Hinkley, change-point bayésien (Adams-MacKay)
Durée espérée d’un régime = 1/(1 − p_ii). Probabilités lissées interdites en temps réel. Nombre de régimes par BIC et validation hors échantillon.
11.9
Panel et évaluation de politiques
—
	•	panel dynamique (Arellano-Bond, Blundell-Bond, biais de Nickell, Sargan, AR(2))
	•	cointégration en panel (Pedroni, Kao, Westerlund)
	•	CCE de Pesaran
	•	erreurs Driscoll-Kraay
	•	différences de différences modernes (Callaway-Sant’Anna, Sun-Abraham, décomposition de Goodman-Bacon), event study, contrôle synthétique
—
11.10
Évaluation de modèles de séries
—
	•	prévisions pseudo hors échantillon (fenêtre glissante vs croissante)
	•	Clark-West (modèles emboîtés)
	•	Giacomini-White
	•	encompassing
	•	Mincer-Zarnowitz
	•	scores de densité (log-score, PIT)
DM en F10.4, MCS en F10.5.
11.11
Fréquences mixtes et temps réel
—
	•	MIDAS (Almon, Beta), U-MIDAS
	•	VAR à fréquences mixtes
	•	modèles à facteurs dynamiques (Giannone-Reichlin-Small)
	•	équations de passage
	•	ragged edge et calendrier de publication
Le moteur de nowcasting est en F12.
11.12
Économétrie financière
—
	•	régressions prédictives (biais de Stambaugh, IVX)
	•	observations chevauchantes (Hodrick, Newey-West)
	•	structure par terme (Campbell-Shiller, Cochrane-Piazzesi)
	•	corrélations asynchrones (Hayashi-Yoshida, effet Epps)
R² hors échantillon attendu très faible (Goyal-Welch).
11.13
Analyse fréquentielle (périmètre à valider)
	•	périodogramme
	•	spectre
	•	cohérence
	•	ondelettes
	•	filtres passe-bande
—
—
11.14
Pipeline de qualification d’une série (règle de sélection de F11)
—
	•	1. fréquence, calendrier, vintage
	•	2. saisonnalité et jours ouvrables
	•	3. ruptures et outliers
	•	4. ordre d’intégration (ADF + KPSS, avec ruptures)
	•	5. autocorrélation (Ljung-Box) et mémoire longue
	•	6. hétéroscédasticité (ARCH-LM)
	•	7. classe de modèle recommandée, avec modèles écartés et raison
—
F11 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F11-P01
Critique
11.1
Série révisée utilisée pour évaluer ce qu’un modèle aurait prévu
Look-ahead
Vintages, données en temps réel
F11-P02
Élevée
11.1
Désaisonnalisation sur tout l’échantillon
Facteurs saisonniers révisés : look-ahead
Désaisonnalisation récursive
F11-P03
Élevée
11.2
Conclure sur un seul test de racine unitaire
Faible puissance de l’ADF près de la racine unitaire
Lecture conjointe ADF + KPSS
F11-P04
Élevée
11.2
Ruptures non traitées
Biais vers le non-rejet de la racine unitaire
Zivot-Andrews, Lee-Strazicich
F11-P05
Élevée
11.2
Mauvais choix de termes déterministes
Test invalide
Stratégie de Dolado et al.
F11-P06
Élevée
11.3
ARIMA sur série à rupture non modélisée
Paramètres faussés
Traiter les ruptures
F11-P07
Élevée
11.3
ARMA sur série hétéroscédastique sans modèle de volatilité
Inférence invalide
Ajouter un modèle de 11.4
F11-P08
Moyenne
11.3
Sur-différenciation
MA non inversible
Contrôle d’inversibilité
F11-P09
Élevée
11.4
GARCH sur échantillon court (de l’ordre de moins de 500 observations, seuil à sourcer)
Estimation instable
INSUFFICIENT_DATA ; EWMA en repli
F11-P10
Élevée
11.4
GARCH sans traiter les ruptures
Persistance artificielle
Tester les ruptures (11.8)
F11-P11
Élevée
11.4
BEKK complet quand N est grand
Sur-paramétrisation
DCC ; modèles à facteurs
F11-P12
Élevée
11.4
α + β ≥ 1 ignoré
Variance non stationnaire
Contrôle ; IGARCH assumé si voulu
F11-P13
Élevée
11.5
VAR dense quand le nombre de paramètres approche T
Sur-ajustement
BVAR ou FAVAR
F11-P14
Élevée
11.5
Granger lu comme causalité structurelle
Causalité prédictive seulement
Étiquette
F11-P15
Élevée
11.5
Identification de Cholesky sans examiner l’ordre
Résultats dépendants de l’ordre
Robustesse aux ordres
F11-P16
Moyenne
11.5
IRF sans bandes de confiance
Fausse précision
Bootstrap ou bayésien
F11-P17
Critique
11.6
Régression en niveaux sans test de cointégration
Régression fallacieuse
Tests F11.2 puis F11.6
F11-P18
Élevée
11.6
Engle-Granger au-delà de deux variables
Un seul vecteur ; asymétrie du choix de la variable dépendante
Johansen
F11-P19
Élevée
11.6
Cointégration supposée stable hors échantillon
Ruptures fréquentes
Test glissant (F4.6)
F11-P20
Moyenne
11.6
Cas déterministe de Johansen mal choisi
Tests invalides
Choix documenté
F11-P21
Élevée
11.7
HP en temps réel sans signaler le biais de fin d’échantillon
Écart de production instable
Bande d’incertitude
F11-P22
Élevée
11.7
HP traité comme modèle de la tendance
Critique de Hamilton
Filtre de Hamilton en alternative
F11-P23
Moyenne
11.7
λ non adapté à la fréquence
Lissage inadéquat
1 600 / 6,25 / 129 600
F11-P24
Critique
11.8
Probabilités lissées de Markov-switching en temps réel
Elles utilisent le futur
Probabilités filtrées seulement
F11-P25
Élevée
11.8
Nombre de régimes choisi sans validation
Sur-segmentation
BIC ; hors échantillon
F11-P26
Moyenne
11.8
Test de Chow avec date de rupture choisie après coup
Test biaisé
Quandt-Andrews, Bai-Perron
F11-P27
Élevée
11.9
Two-way fixed effects avec traitement échelonné et effets hétérogènes
Poids négatifs, biais
Callaway-Sant’Anna, Sun-Abraham
F11-P28
Élevée
11.9
Prolifération d’instruments en GMM de panel
Surajustement
Limiter les instruments ; Sargan / Hansen
F11-P29
Élevée
11.10
Diebold-Mariano sur modèles emboîtés
Statistique non normale
Clark-West
F11-P30
Moyenne
11.10
Évaluation sur une seule fenêtre
Instable
Rolling-origin
F11-P31
Élevée
11.11
Ragged edge ignoré
Biais de nowcast
Calendrier de publication géré
F11-P32
Élevée
11.12
Régression à horizon long avec observations chevauchantes sans correction
Inférence invalide
Hodrick, Newey-West
F11-P33
Élevée
11.12
Régression prédictive sans correction du biais de Stambaugh
Régresseur persistant
IVX ou correction
F11-P34
Moyenne
11.13
Spectre calculé sur séries non stationnaires
Fuite spectrale
Détendance ; fenêtre
F11 · Hypothèses testables et contrôles
	•	stationnarité
	•	absence de ruptures
	•	résidus blancs
	•	stabilité des paramètres
	•	exogénéité
	•	absence de variables omises non stationnaires
F11 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Diagnostic d’une série temporelle
Pipeline de qualification 11.14
F11.1–11.8, F10.4
Analyse de la relation entre deux séries
Corrélation vs cointégration vs Granger, avec choix automatique OLS / ECM / ARDL / VAR
F11.2, F11.5, F11.6, F10.6
Détection de régimes et de ruptures
Markov-switching, tests de rupture ; seules les probabilités filtrées en temps réel
F11.8
F11 · Règles d’attribution et notes
	•	Filtre HP : propriétaire F11.7 ; appelé par F15.3 et F15.10 (écart crédit/PIB, version unilatérale).
	•	r*, NAIRU, output gap : propriétaires F15.3 / F15.5 ; F11.7 fournit le moteur.
	•	EWMA : propriétaire F11.4 ; appelé par F4.1 et F19.3 (doublon à trancher).
Famille 12 — Prévision et simulation
F12 · Carte d’identité
Rubrique
Contenu
Rôle
F11 estime et diagnostique ; F12 produit des prévisions et trajectoires simulées, et les évalue. Aucune prévision sans baseline ni mesure d’incertitude ; chaque prévision est archivée de façon immuable.
Appelle (amont)
F10, F11, F13, F15
Appelée par (aval)
Toutes les familles (baselines, métriques) ; F3.10, F7.4, F9.5, F19, F20.7
Propriétaire de
	•	Cadre de prévision, baselines, métriques (12.1, 12.6)
	•	Monte Carlo et Longstaff-Schwartz (12.9)
	•	Générateurs de scénarios économiques (12.10)
	•	Sensibilité globale (12.11)
	•	Options réelles et décision (12.12)
Contenu
13 sous-domaines · 27 pièges (dont 3 critiques) · 4 moteur(s) N3
F12 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
12.1
Cadre de prévision
—
	•	type de sortie (point, intervalle, densité, scénario)
	•	horizon
	•	fonction de perte (symétrique, asymétrique, LINEX, pinball)
	•	prévision directe vs itérative
	•	baselines obligatoires (naïve, naïve saisonnière, drift, marche aléatoire)
Aucune prévision sans baseline ni incertitude. Journal de prévisions immuable.
12.2
Méthodes de lissage et statistiques
—
	•	moyennes mobiles
	•	lissage exponentiel simple, Holt, Holt-Winters
	•	ETS (Hyndman, espace d’état)
	•	tendance amortie (Gardner-McKenzie)
	•	Theta
	•	Croston / SBA / TSB (demande intermittente)
	•	TBATS
	•	auto-ARIMA (Hyndman-Khandakar)
	•	STL + ETS
—
12.3
Prévision économétrique
—
	•	ARIMA / ARDL / ECM
	•	VAR et BVAR
	•	modèles à facteurs
	•	régression dynamique avec prédicteurs (F11)
—
12.4
Apprentissage automatique pour séries
—
	•	gradient boosting avec retards et variables calendaires
	•	N-BEATS / N-HiTS
	•	Temporal Fusion Transformer
	•	DeepAR
	•	LSTM
	•	modèles de fondation (Chronos, TimesFM, Moirai : exploratoires)
Validation en origine glissante, contrôle des fuites, baseline (F10.9). M4 et M5 : les combinaisons simples sont difficiles à battre.
12.5
Combinaison de prévisions
—
	•	moyenne simple (forecast combination puzzle)
	•	poids inverses des erreurs
	•	Granger-Ramanathan
	•	BMA
	•	stacking
	•	FFORMA
	•	enquêtes de prévisionnistes (SPF, Blue Chip)
	•	pooling linéaire vs logarithmique
	•	extremizing (Satopää)
La moyenne simple est toujours calculée comme benchmark.
12.6
Métriques d’évaluation
	•	ME, MAE, RMSE, MAPE, sMAPE, MASE (Hyndman-Koehler), RMSSE, Theil U, WAPE
	•	probabilistes : pinball loss, CRPS, interval score (Winkler), log-score, couverture empirique, PIT, Brier (fiabilité, résolution, incertitude)
—
Toute prévision rapportée avec skill score vs baseline et couverture empirique.
12.7
Incertitude et intervalles
—
	•	intervalles analytiques
	•	bootstrap (résidus, blocs, sieve)
	•	conformal prediction (split, CQR, adaptive conformal inference, Gibbs-Candès)
	•	quantile regression forests
	•	fan charts
	•	prévisions de densité
—
12.8
Prévisions spécialisées
—
	•	entreprise : drivers vs extrapolation, reference class forecasting (Kahneman-Lovallo), fade de croissance, biais d’optimisme des analystes
	•	macro : nowcasting (DFM, MIDAS, bridge), probit / logit de récession (Estrella-Mishkin)
	•	hiérarchique : bottom-up, top-down, MinT
	•	démographie : cohortes, Lee-Carter, CBD
Rendements d’actions : pas de prévision ponctuelle court terme (F11.12).
12.9
Simulation Monte Carlo
	•	erreur standard
	•	n = (z·σ/ε)²
	•	tests de convergence
	•	réduction de variance : antithétiques, variables de contrôle, échantillonnage préférentiel, stratifié, hypercube latin, quasi-Monte Carlo (Sobol, Halton brouillés)
	•	schémas : Euler-Maruyama, Milstein, QE d’Andersen (Heston), schéma exact CIR (khi-deux non centré), pont brownien
	•	processus : GBM, OU, CIR, Heston, SABR, sauts (Merton, Kou), variance-gamma, changement de régime, corrélation par Cholesky (F10.8) ou copules (F10.2)
	•	produits : options américaines (Longstaff-Schwartz), path-dependent, grecs (pathwise, likelihood ratio, bump)
—
12.10
Trajectoires de portefeuille et générateurs de scénarios
—
	•	bootstrap historique (par blocs)
	•	Monte Carlo paramétrique
	•	scénarios conditionnés au régime
	•	projection de retraite et décumulation (F9.5)
	•	probabilité de succès d’un objectif
	•	générateurs de scénarios économiques (ESG) : risk-neutral (martingale test, market-consistency test), real-world
Ne jamais mélanger les deux mondes dans un même calcul.
12.11
Scénarios, sensibilité, stress
—
	•	scénarios déterministes et arbres de scénarios
	•	sensibilité locale (tornado)
	•	sensibilité globale (Sobol, Morris, PAWN)
	•	analyse d’incertitude
	•	reverse stress test
	•	prévisions conditionnelles (Waggoner-Zha)
Lien F19 pour l’agrégation des risques.
12.12
Décision sous incertitude
—
	•	arbres de décision
	•	VAN espérée
	•	valeur de l’information (EVPI, EVSI)
	•	options réelles (binomial, Black-Scholes, Datar-Mathews)
	•	files d’attente (M/M/1, M/M/c, Erlang C ; formules F20.9)
	•	simulation à événements discrets
—
12.13
Validation des simulateurs et des prévisions
	•	tests de moments
	•	martingale test
	•	comparaison à la formule fermée
	•	sensibilité au nombre de chemins
	•	reproductibilité (graine, F10.11)
	•	suivi de dérive (PSI, F10.12)
—
Un des trois protocoles de validation à harmoniser.
F12 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F12-P01
Critique
12.1
Prévision sans baseline ni mesure d’incertitude
La valeur ajoutée est invérifiable
Baseline et intervalle obligatoires
F12-P02
Élevée
12.1
Prévisions non archivées
Évaluation ex post impossible
Journal immuable
F12-P03
Élevée
12.1
Fonction de perte non alignée avec la décision
Mauvais critère optimisé
Perte explicite
F12-P04
Élevée
12.2
Holt-Winters sur série à rupture
Niveau et saison faussés
Détection de ruptures préalable
F12-P05
Moyenne
12.2
Croston sur série continue
Mal adapté
Choix selon l’intermittence
F12-P06
Élevée
12.2
MAPE sur série proche de zéro
Explose
MASE, RMSSE
F12-P07
Élevée
12.4
Deep learning sur série courte ou très bruitée
Surapprentissage
Baseline et combinaisons simples
F12-P08
Élevée
12.4
Modèles de fondation présentés comme fiables
Statut exploratoire
Étiquetage
F12-P09
Élevée
12.4
Découpage aléatoire train/test
Fuites
Origine glissante
F12-P10
Moyenne
12.5
Poids estimés complexes alors que la moyenne simple suffit
Forecast combination puzzle
Moyenne simple en benchmark
F12-P11
Élevée
12.6
MAPE ou RMSE sans skill score
Aucun contexte
Skill vs baseline + couverture
F12-P12
Élevée
12.7
Intervalles gaussiens pour variables à queues épaisses ou bornées (taux, ratios, prix positifs)
Couverture fausse
Bootstrap, conformal, transformation
F12-P13
Élevée
12.7
Ignorer l’incertitude de paramètres et de modèle
Intervalles trop étroits
Bootstrap ; combinaisons
F12-P14
Moyenne
12.8
Prévision ponctuelle de rendements d’actions à court terme
R² hors échantillon quasi nul
Probabilités ; scénarios
F12-P15
Élevée
12.8
Croissance d’entreprise extrapolée sans fade
Optimisme systématique
Reference class ; fade
F12-P16
Élevée
12.8
Nowcast sans ragged edge ni révisions
Biais
Calendrier de publication
F12-P17
Critique
12.9
Monte Carlo quand une formule fermée exacte existe
Bruit inutile
Formule fermée
F12-P18
Élevée
12.9
Barrières surveillées en discret sans correction
Biais (Broadie-Glasserman-Kou)
Correction de barrière
F12-P19
Élevée
12.9
Trop peu de chemins pour des quantiles extrêmes (VaR 99,9 %)
Erreur d’estimation énorme
Nombre de chemins calculé ; EVT
F12-P20
Élevée
12.9
Euler pour processus à variance (Heston, CIR) sans garde-fou
Variance négative
QE d’Andersen, schéma exact
F12-P21
Moyenne
12.9
Simulation sans graine
Non reproductible
Graine et générateur journalisés
F12-P22
Critique
12.10
Mélange d’ESG risk-neutral et real-world dans un même calcul
Incohérence de mesure
Séparation stricte
F12-P23
Élevée
12.10
Bootstrap i.i.d. de rendements pour projection longue
Détruit la dépendance
Bootstrap par blocs
F12-P24
Élevée
12.11
Tornado sur variables corrélées traitées comme indépendantes
Hiérarchie fausse
Sensibilité globale (Sobol)
F12-P25
Élevée
12.12
Options réelles quand la flexibilité n’est pas exerçable ou exclusive
Surévaluation
Vérifier exercibilité et exclusivité
F12-P26
Moyenne
12.12
EVPI prise pour la valeur réelle de l’information
Borne supérieure
EVSI
F12-P27
Moyenne
12.13
Simulateur non validé sur cas connus
Erreurs silencieuses
Tests de moments, formule fermée
F12 · Hypothèses testables et contrôles
	•	stabilité du processus générateur
	•	représentativité de l’historique
	•	absence de fuite
	•	calibration des intervalles
F12 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Prévision d’une série
Qualification F11.14, plusieurs modèles + baseline + combinaison + intervalles + évaluation hors échantillon
F11.14, F12.1–12.7
Simulation de trajectoires de portefeuille ou d’objectif
Bootstrap, Monte Carlo, probabilité de succès
F12.9, F12.10, F9.5
Analyse de sensibilité et d’incertitude d’un modèle
Sobol, tornado, propagation d’incertitude
F12.11, F19.11
Nowcasting macro
DFM, MIDAS, bridge avec ragged edge
F11.11, F12.8, F15.8
F12 · Règles d’attribution et notes
	•	Longstaff-Schwartz : propriétaire F12.9 ; appelé par F7.4.
	•	Files d’attente : simulation F12.12, formules analytiques F20.9.
	•	Protocole de validation : trois lieux à harmoniser (F4.6, F12.13, F19.4).
Famille 13 — Microéconomie quantitative
F13 · Carte d’identité
Rubrique
Contenu
Rôle
Offre et demande, élasticités (cœur de la famille), consommateur, producteur, pouvoir de marché, jeux, information, économie publique, travail, prix et valeur client, microéconométrie.
Appelle (amont)
F1.2 (actualisation), F10.6 (IV, panel), F11.9 (DiD), F20.2 (DEA)
Appelée par (aval)
F7.5, F8.8, F18 (élasticités, Marshall-Lerner), F9 (utilité), F5.7 (survie), F10.9 (Shapley), F14.11 (Shapley), F15, F17
Propriétaire de
	•	Élasticités et condition de Marshall-Lerner (13.2)
	•	Utilité et aversion au risque : CRRA, CARA (13.3)
	•	Valeur de Shapley (13.6)
	•	Analyse de survie (13.11)
	•	Analyse coût-bénéfice (13.8)
	•	HHI (marché)
Contenu
12 sous-domaines · 22 pièges (dont 2 critiques) · 3 moteur(s) N3
F13 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
13.1
Offre, demande, équilibre
	•	fonctions de demande et d’offre (linéaire, log-linéaire, CES)
	•	équilibre, statique comparative
	•	surplus du consommateur et du producteur, perte sèche
	•	plafonds, planchers, quotas, subventions
	•	incidence d’une taxe : part supportée par le consommateur = ε_s / (ε_s − ε_d), avec ε_d < 0
—
Distinguer incidence légale et économique.
13.2
Élasticités (cœur de F13)
	•	élasticité-prix propre (ponctuelle, d’arc), croisée, revenu, offre
	•	élasticités de substitution (Allen, Hicks, Morishima)
	•	pass-through
	•	condition de Marshall-Lerner ∣ε_X∣ + ∣ε_M∣ > 1
	•	Estimation d’une élasticité (arbre déterministe) : 1) variation exogène (expérience, A/B test, expérience naturelle) → estimation directe ; 2) sinon instrument valide → 2SLS (F10.6) avec test de force et test d’endogénéité (Durbin-Wu-Hausman) ; 3) sinon panel à effets fixes ; 4) sinon valeur de la littérature avec intervalle large, résultat étiqueté « non identifié »
	•	systèmes de demande : AIDS, QUAIDS, Rotterdam, translog, BLP (produits différenciés), contraintes de Slutsky (adding-up, homogénéité, symétrie, négativité semi-définie)
	•	dynamique : court vs long terme (ajustement partiel, Koyck, ARDL), élasticité d’offre (Nerlove), loi d’Engel, élasticité du revenu imposable (ETI), élasticités du travail (Frisch, Marshall, Hicks)
Contrôles : signe et plage plausibles, stabilité temporelle, cohérence avec la théorie.
13.3
Théorie du consommateur
—
	•	utilités (Cobb-Douglas, CES, Stone-Geary, quasi-linéaire, Leontief)
	•	demandes marshalliennes et hicksiennes
	•	identité de Roy, lemme de Shephard, équation de Slutsky
	•	variations compensatrice et équivalente
	•	préférences révélées (GARP, Afriat)
	•	choix intertemporel (équation d’Euler)
	•	risque : utilité espérée (CRRA, CARA), prime d’Arrow-Pratt ≈ ½·A·σ², équivalent certain
	•	comportemental (périmètre à valider) : prospect theory, actualisation hyperbolique et quasi-hyperbolique (β-δ)
Le comportemental est descriptif, pas une prévision individuelle ; paramètres à sourcer.
13.4
Théorie du producteur et coûts
—
	•	fonctions de production (Cobb-Douglas, CES, translog, Leontief)
	•	rendements d’échelle, TMST
	•	minimisation des coûts, structures de coûts
	•	économies d’échelle et de gamme
	•	courbe d’expérience (loi de Wright)
	•	estimation : Olley-Pakes, Levinsohn-Petrin, Ackerberg-Caves-Frazer
	•	frontière stochastique (SFA), DEA, indices de Malmquist
DEA : méthode ici, résolution en F20.2.
13.5
Pouvoir de marché et structures de marché
	•	indice de Lerner L = (P − C)/P = 1/∣ε∣ (monopole)
	•	HHI, CR4
	•	markup
	•	Cournot (n firmes symétriques, P = a − bQ, coût c : q* = (a − c)/(b(n + 1)))
	•	Bertrand, Stackelberg
	•	concurrence monopolistique (Dixit-Stiglitz), Hotelling, logit et nested logit
	•	discrimination tarifaire (1er, 2e, 3e degré), Ramsey pricing, tarif binôme
	•	mesure empirique : Panzar-Rosse, indicateur de Boone, markup par la production (De Loecker-Warzynski)
	•	fusions : UPP, GUPPI, ratio de diversion, simulation de fusion
Seuils HHI des autorités à sourcer et dater.
13.6
Théorie des jeux
calcul d’équilibres (énumération des supports, Lemke-Howson)
	•	Nash (pur, mixte), dominance, équilibre parfait en sous-jeux, jeux bayésiens
	•	jeux répétés et collusion (condition sur le facteur d’actualisation)
	•	négociation (Nash, Rubinstein)
	•	signalement (Spence), sélection adverse (Akerlof)
	•	valeur de Shapley (synergies, SHAP)
	•	enchères (premier prix, Vickrey, anglaise, équivalence des revenus, malédiction du vainqueur)
—
13.7
Information et incitations
—
	•	principal-agent (participation, compatibilité incitative)
	•	risque moral
	•	assurance (Rothschild-Stiglitz)
	•	rationnement du crédit (Stiglitz-Weiss)
	•	rémunération optimale
—
13.8
Économie publique et évaluation
	•	inégalités : Lorenz, Gini, Theil, Atkinson
	•	taux de recettes maximal (Diamond-Saez)
	•	analyse coût-bénéfice (VAN sociale, taux d’actualisation social ρ = δ + η·g, ratio coût-bénéfice, prix fictifs, valeur statistique de la vie et du temps)
	•	externalités (taxe pigouvienne, Coase, prix social du carbone, coût marginal d’abattement)
	•	biens publics (condition de Samuelson)
	•	évaluation contingente, choice experiments, prix hédoniques (Rosen)
	•	coût-efficacité (ICER, QALY)
Liens : F1.2 (actualisation), F17 (évaluation de politiques).
13.9
Marché du travail (micro)
—
	•	offre de travail
	•	équation de Mincer ln w = α + β·S + γ·X + δ·X²
	•	rendement de l’éducation (IV)
	•	décomposition d’Oaxaca-Blinder
	•	salaire minimum (monopsone, DiD)
	•	différentiels compensateurs
Liens F9.10 (capital humain), F15.5.
13.10
Prix et valeur client
—
	•	pricing optimal (règle de markup)
	•	Van Westendorp, Gabor-Granger
	•	analyse conjointe
	•	valeur économique pour le client
	•	yield management (EMSR, surréservation)
	•	tarification dynamique
	•	CLV = m·r/(1 + d − r) (marge m, rétention r, actualisation d ; timing à figer)
	•	cohortes de rétention
Lien F2.10 (CAC / LTV).
13.11
Microéconométrie
—
	•	choix discret (logit multinomial et limite IIA, nested, mixed logit)
	•	sélection de Heckman
	•	Tobit
	•	modèles de comptage (Poisson, binomiale négative, zero-inflated)
	•	analyse de survie (Kaplan-Meier, Cox, test de Schoenfeld)
Liens F5.7 (hazard de défaut), F13.10 (churn).
13.12
Équilibre général (renvoi)
—
boîte d’Edgeworth, Walras : théorie
Les modèles calibrés (CGE) et entrées-sorties sont en F15.
F13 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F13-P01
Critique
13.2
OLS prix-quantité sur points d’équilibre
Problème d’identification : on n’estime ni l’offre ni la demande
Arbre de sélection ; instrument ou variation exogène ; sinon « non identifié »
F13-P02
Élevée
13.2
Élasticité d’arc pour de grands chocs
Approximation dégradée
Élasticité ponctuelle ou modèle complet
F13-P03
Élevée
13.2
Élasticité constante sur une large plage de prix
Une demande linéaire a une élasticité variable
Spécification adaptée (CES / log-log vs linéaire)
F13-P04
Élevée
13.2
Instrument jugé fort par F > 10 seul
Règle usuelle dépassée pour l’inférence
Stock-Yogo, Anderson-Rubin
F13-P05
Moyenne
13.2
Élasticité de court terme appliquée à un horizon long
Ajustement partiel
Court vs long terme explicites
F13-P06
Élevée
13.1
Incidence légale confondue avec incidence économique
La charge dépend des élasticités
Formule d’incidence
F13-P07
Élevée
13.3
Comportemental (prospect theory) pour prévoir un individu
Descriptif seulement
Étiquette ; paramètres sourcés
F13-P08
Élevée
13.3
Aversion au risque supposée uniforme
Hétérogénéité
Plage de paramètres ; sensibilité
F13-P09
Élevée
13.4
Cobb-Douglas quand l’élasticité de substitution diffère nettement de 1
Spécification inadaptée
CES ou translog
F13-P10
Élevée
13.4
DEA avec échantillon trop petit (règle n ≥ max{m·s, 3(m + s)}) ou outliers
Frontière non discriminante
Contrôle de taille ; super-efficacité
F13-P11
Moyenne
13.4
PTF lue comme innovation
Résidu de mesure
Étiqueter
F13-P12
Critique
13.5
HHI sans définition du marché pertinent
Concentration dépend de la définition
Test du monopoleur hypothétique
F13-P13
Élevée
13.5
Seuils HHI non datés
Les seuils ont changé (US : 2 500 jusqu’en 2023, 1 800 depuis les lignes directrices de décembre 2023)
Seuil, juridiction et date dans l’entrée
F13-P14
Élevée
13.5
Cournot sur produits fortement différenciés
Hypothèse d’homogénéité
Bertrand différencié, logit
F13-P15
Élevée
13.6
Nash comme prédiction sans examiner la multiplicité des équilibres
Plusieurs équilibres ; rationalité limitée
Lister tous les équilibres
F13-P16
Élevée
13.8
Taux d’actualisation social appliqué sans sensibilité
Résultat dominé par ρ
Plage de ρ ; sensibilité
F13-P17
Moyenne
13.8
Valeur statistique de la vie non sourcée par juridiction
Paramètre politique
Paramétrer et dater
F13-P18
Élevée
13.9
Équation de Mincer en OLS avec endogénéité de l’éducation
Biais d’habileté
IV
F13-P19
Élevée
13.10
CLV à rétention constante avec churn hétérogène ou décroissant
Surestime la valeur
BG/NBD, Pareto/NBD
F13-P20
Moyenne
13.10
Timing du CLV non précisé
Écart d’un facteur (1 + d)
Convention figée
F13-P21
Élevée
13.11
Logit multinomial avec alternatives proches (IIA)
Substitutions irréalistes
Nested ou mixed logit
F13-P22
Élevée
13.11
Survie sans test de proportionnalité (Cox)
Modèle mal spécifié
Test de Schoenfeld
F13 · Hypothèses testables et contrôles
	•	identification (instruments valides et forts)
	•	exogénéité
	•	agrégation
	•	stabilité des préférences
	•	définition du marché
F13 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Analyse d’un marché
Élasticités, structure, incidence d’un choc ou d’une taxe
F13.1, F13.2, F13.5
Analyse d’impact d’une fusion ou d’une politique de prix
UPP, GUPPI, simulation de fusion, markup
F13.5, F13.10
Analyse coût-bénéfice
VAN sociale, sensibilité au taux d’actualisation, externalités
F13.8, F1.2
F13 · Règles d’attribution et notes
	•	Marshall-Lerner : propriétaire F13.2 ; appelée par F8.8 et F18.
	•	Utilité et aversion au risque : propriétaire F13.3 ; appelées par F9.
	•	Valeur de Shapley : propriétaire F13.6 ; appelée par F10.9 (SHAP) et F14.11.
	•	Analyse de survie : propriétaire F13.11 ; appelée par F5.7.
	•	Frontière F13.8 / F17.7 pour l’évaluation de politiques : à trancher.
Famille 14 — Indices de prix et de quantités
F14 · Carte d’identité
Rubrique
Contenu
Rôle
Le choix de la formule d’indice est tranché une seule fois ici et réutilisé par F1.8 (déflation), F2 (prix-volume), F8.3 (taux de change réel) et F15 (PIB, inflation).
Appelle (amont)
F1.8 (déflation), F10 (régression hédonique)
Appelée par (aval)
F1.8, F2.12, F8.3, F15, F17, F18.2
Propriétaire de
	•	Formules d’indices (Laspeyres, Paasche, Fisher, Törnqvist, Lowe)
	•	Indices élémentaires (Jevons, Dutot, Carli)
	•	Chaînage et rebasage
	•	PPA (EKS, Geary-Khamis)
	•	Décomposition prix-volume-mix (14.11)
	•	Indices composites (14.10)
Contenu
12 sous-domaines · 21 pièges (dont 2 critiques) · 3 moteur(s) N3
F14 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
14.1
Fondations
	•	indice de valeur = indice de prix × indice de quantité
	•	Laspeyres P_L = Σp₁q₀/Σp₀q₀
	•	Paasche P_P = Σp₁q₁/Σp₀q₁
	•	Fisher = √(P_L·P_P)
	•	Törnqvist = Π(p₁/p₀)^((s₀+s₁)/2)
	•	Marshall-Edgeworth, Walsh, Lowe, Young
	•	rebasage, taux de variation, périodes de référence
—
—
14.2
Indices élémentaires
	•	Jevons (moyenne géométrique des rapports de prix)
	•	Dutot
	•	Carli
	•	harmonique
	•	inégalité Carli ≥ Jevons ≥ harmonique
	•	CPD (country-product-dummy)
	•	imputation des prix manquants (reconduction vs imputation)
	•	produits saisonniers
	•	valeurs unitaires
Jevons par défaut si substitution plausible, Dutot pour produits homogènes, Carli à éviter.
14.3
Choix de la formule d’agrégation (règle de sélection de F14)
—
	•	approche axiomatique (identité, proportionnalité, commensurabilité, réversibilité, réversibilité des facteurs, monotonie, circularité)
	•	approche économique (indice de Konüs : sous préférences homothétiques P_L ≥ P_K ≥ P_P)
	•	indices superlatifs (Fisher, Törnqvist, Walsh)
	•	arbre : temps réel → Lowe ou Laspeyres modifié ; ex post → Fisher ou Törnqvist ; comparaison spatiale → multilatéral (14.6)
—
14.4
Chaînage, rebasage, raccordement
—
	•	chaînage vs base fixe, dérive de chaînage
	•	raccordement de séries (recouvrement, mouvement, moyenne)
	•	indices en volume chaînés (pratique SEC 2010 / SCN 2008)
Les volumes chaînés ne sont pas additifs. Déflateur implicite = valeur nominale / volume.
14.5
Qualité et nouveaux produits
—
	•	modèle apparié
	•	hédonique (time-dummy, imputation, caractéristiques)
	•	ajustement de qualité par coût d’option
	•	nouveaux biens (prix de réservation, Hausman)
	•	shrinkflation (ajustement par unité)
—
14.6
Données massives et indices multilatéraux
—
	•	scanner data, web scraping
	•	GEKS, GEKS-Törnqvist, Geary-Khamis, CCDI, TPD pondéré
	•	fenêtre glissante (RYGEKS), méthodes de raccordement (WISP, window, movement, mean)
	•	filtres d’écrêtage et de « dumping »
Risque central : dérive de chaînage sur données à fort turnover.
14.7
Inflation : mesure et décomposition
	•	IPC, IPCH, déflateur du PIB, déflateur de la consommation (PCE), prix de production, prix d’import et d’export
	•	glissement annuel, variation mensuelle, annualisation (3 mois : (I_t/I_{t−3})⁴ − 1), effet de base, acquis
	•	contributions par poste (Laspeyres à poids fixes : ω_i·(I_i,t − I_i,t−12)/I_t−12, indices sur même base 100)
	•	inflation sous-jacente (hors alimentation et énergie, moyenne tronquée type Dallas Fed, médiane pondérée type Cleveland Fed, sticky-price type Atlanta Fed, composante commune par facteurs)
	•	inflation par quintile de revenu, inflation personnalisée
Les traitements du logement occupé par le propriétaire diffèrent entre IPC US et IPCH.
14.8
Indices de prix spécifiques
—
	•	immobilier (ventes répétées type Case-Shiller, hédonique, SPAR, stratification, Eurostat RPPI)
	•	salaires et coût du travail (ECI)
	•	prix de production, loyers, services
	•	transaction vs expertise (lissage, F9.11)
—
14.9
Volumes, productivité, parités
—
	•	production industrielle, PIB en volume
	•	TFP par indices de Törnqvist (KLEMS)
	•	termes de l’échange (P_x/P_m)
	•	PPA (EKS / GEKS-Fisher, Geary-Khamis, dollars internationaux)
	•	comparaisons spatiales
—
14.10
Indices composites
—
	•	normalisation (min-max, z-score, rang)
	•	pondération (équipondéré, ACP, DFM, inverse-volatilité)
	•	agrégation linéaire vs géométrique (compensabilité)
	•	robustesse (Monte Carlo sur les poids)
	•	exemples : indices de conditions financières (GS, NFCI), indices de diffusion, PMI (% en hausse + 0,5 × % stable), indicateurs avancés, surprises macro
Tout composite est une heuristique ; sensibilité aux poids publiée.
14.11
Applications d’entreprise
	•	indexation de contrats P = P₀·(a + b·I/I₀)
	•	clauses de révision de prix, indices de loyers
	•	décomposition prix-volume-mix : ΔV = Σq₀Δp + Σp₀Δq + ΣΔpΔq, avec choix explicite d’affectation du terme croisé (séquentiel, symétrique, Shapley)
	•	effets change, périmètre, organique
Usage contractuel : indice publié officiel (provisoire vs définitif, arrondis), jamais une valeur recalculée. Paramétré par juridiction.
14.12
Contrôles transverses
—
	•	identité V = P × Q (Fisher exact)
	•	ordre Paasche ≤ Fisher ≤ Laspeyres sous substitution normale
	•	écart de circularité chaîné vs direct
	•	base et date de publication
	•	ruptures de série lors d’un changement méthodologique
	•	unités et devise
	•	déflateur cohérent avec le périmètre du flux
—
F14 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F14-P01
Élevée
14.1
Indice de Laspeyres présenté comme coût de la vie
Biais de substitution
Fisher ou Törnqvist ex post ; documenter le biais
F14-P02
Élevée
14.2
Carli utilisé comme indice élémentaire
Biais haussier, viole la réversibilité
Jevons ou Dutot
F14-P03
Élevée
14.2
Valeurs unitaires utilisées comme prix
Aucun contrôle de qualité (mix)
Prix à qualité constante ; signaler
F14-P04
Élevée
14.2
Imputation des prix manquants par reconduction prolongée
Prix figés, inflation sous-estimée
Imputation ; limite de durée
F14-P05
Critique
14.4
Contributions à la croissance par simple soustraction de volumes chaînés
Les volumes chaînés ne sont pas additifs
Formule spécifique de contribution
F14-P06
Élevée
14.4
Raccordement de séries sans période de recouvrement
Rupture de niveau
Recouvrement, mouvement ou moyenne
F14-P07
Élevée
14.4
Dérive de chaînage sur données à fort turnover
Biais cumulé
Multilatéral (GEKS, fenêtre glissante)
F14-P08
Élevée
14.5
Modèle apparié seul pour des produits à cycle de vie court
Biais d’obsolescence
Hédonique, time-dummy
F14-P09
Élevée
14.5
Shrinkflation non corrigée
Hausse de prix masquée
Ajustement par unité
F14-P10
Élevée
14.7
IPC lu comme coût de la vie exact
IPC ≠ indice de Konüs
Étiqueter ; indices par quintile
F14-P11
Élevée
14.7
Inflation « hors alimentation et énergie » comme sous-jacente en choc d’offre multisectoriel
Exclusion arbitraire
Médiane pondérée, tronquée, sticky-price
F14-P12
Élevée
14.7
Contributions par poste avec indices sur bases différentes
Calcul faux
Rebaser sur la même base 100
F14-P13
Moyenne
14.7
IPC US et IPCH comparés sans traitement du logement propriétaire
Définitions différentes
Notice de comparabilité
F14-P14
Moyenne
14.7
Annualisation d’une variation mensuelle ou trimestrielle bruitée
Amplifie le bruit
Moyenne mobile ; intervalles
F14-P15
Élevée
14.8
Indice immobilier basé sur expertises pris pour des transactions
Lissage
Ventes répétées, hédonique
F14-P16
Moyenne
14.9
PPA appliquée aux transactions financières
Concept de comparaison de consommation
Réserver aux comparaisons réelles
F14-P17
Élevée
14.10
Composite présenté comme mesure objective
Heuristique dépendant des poids
Sensibilité aux poids publiée
F14-P18
Moyenne
14.10
Agrégation linéaire avec compensabilité totale
Un composant extrême compense les autres
Moyenne géométrique ; test
F14-P19
Critique
14.11
Indexation contractuelle avec valeur recalculée plutôt que publiée
Non conforme (provisoire/définitif, arrondis)
Indice officiel publié ; juridiction paramétrée
F14-P20
Élevée
14.11
Terme croisé PVM alloué arbitrairement
Résultats dépendants de l’ordre
Choix explicite : séquentiel, symétrique, Shapley
F14-P21
Élevée
14.12
Déflateur incohérent avec le périmètre du flux
Réel faussé
Contrôle de périmètre
F14 · Hypothèses testables et contrôles
	•	substitution (corrélation prix-quantité)
	•	stabilité des poids
	•	homogénéité de qualité
	•	disponibilité des quantités
	•	données manquantes
F14 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Passage en termes réels et comparaisons
Choix de l’indice, rebasage, raccordement, contrôles
F14.1–14.4, F14.12
Décomposition de l’inflation
Contributions, mesures sous-jacentes, effets de base
F14.7
Décomposition prix-volume-mix d’une variation de CA ou de marge
Effets prix, volume, mix, change, périmètre
F14.11, F2.12
F14 · Règles d’attribution et notes
	•	PPA : propriétaire F14.9 ; appelée par F8.3.
	•	Prix-volume-mix : propriétaire F14.11 ; appelé par F2.12.
	•	Indices composites : propriétaire F14.10 ; appelés par F15, F17.11, F18.7, F19.
Famille 15 — Macroéconomie quantitative
F15 · Carte d’identité
Rubrique
Contenu
Rôle
Structure et dynamique de l’économie : comptabilité nationale, croissance, cycle, inflation, travail, demande agrégée, modèles structurels, indicateurs, démographie, cycles financiers, bornes de plausibilité. F16 : monnaie et banques ; F17 : politiques ; F18 : commerce international.
Appelle (amont)
F11 (Kalman, HP, régimes), F12.8 (nowcasting), F14 (indices), F13
Appelée par (aval)
F3.2 (bornes de g), F5.3, F5.8, F16.2, F17, F18, F19.14
Propriétaire de
	•	Output gap, r*, NAIRU (15.3, 15.5)
	•	Entrées-sorties de Leontief (15.1)
	•	Comptabilité de la croissance (15.2)
	•	Loi d’Okun, courbe de Phillips (15.4, 15.5)
	•	Bibliothèque de bornes de plausibilité (15.11)
Contenu
11 sous-domaines · 22 pièges (dont 2 critiques) · 4 moteur(s) N3
F15 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
15.1
Comptabilité nationale
	•	identités du PIB (production, dépense, revenu)
	•	valeur ajoutée, comptes sectoriels
	•	S − I = CA (identité extérieure ; BoP détaillée en F18)
	•	soldes sectoriels (Godley)
	•	taux d’épargne, taux de marge, partage de la valeur ajoutée, acquis de croissance
	•	entrées-sorties (Leontief : x = (I − A)⁻¹·d, multiplicateurs de production et d’emploi, Ghosh)
	•	matrice de comptabilité sociale
	•	modèles stock-flux cohérents (SFC)
Contrôles : identités vérifiées, résidu statistique, contributions via F14.4, vintages et révisions.
15.2
Croissance et productivité
—
	•	comptabilité de la croissance (Solow : g_Y = α·g_K + (1 − α)·g_L + g_A)
	•	stock de capital (inventaire permanent K_t = (1 − δ)K_{t−1} + I_t)
	•	Solow-Swan (k* = (s/(n + g + δ))^(1/(1−α)), règle d’or)
	•	convergence β et σ
	•	croissance endogène (AK, Romer)
	•	croissance potentielle par fonction de production
—
15.3
Cycle et écart de production
	•	règle de Sahm (hausse du chômage moyen sur 3 mois d’au moins 0,5 pt au-dessus de son minimum sur 12 mois)
	•	pente de la courbe, PMI, indicateurs avancés, indice de diffusion
	•	output gap (HP, fonction de production, composantes inobservables, Blanchard-Quah, Hamilton, Beveridge-Nelson)
	•	datation (Bry-Boschan, NBER, CEPR), cycle classique vs de croissance
	•	probabilité de récession (probit, logit, Markov-switching F11.8)
	•	solde structurel (ajusté du cycle, semi-élasticités à sourcer)
	•	r* (Holston-Laubach-Williams via F11.7)
Propriétaire de l’output gap et de r*.
15.4
Inflation : dynamique et modèles
—
	•	courbe de Phillips (classique, avec anticipations, néo-keynésienne π_t = β·E_t π_{t+1} + κ·x_t, hybride, non linéaire)
	•	anticipations (enquêtes, breakevens F5.1)
	•	décomposition offre-demande (SVAR à signes, prix-quantités type Shapiro / SF Fed, Bernanke-Blanchard)
	•	décomposition du déflateur (coût salarial unitaire + profit unitaire + impôts unitaires, type BCE)
	•	pass-through (change F8.8, énergie)
	•	boucle prix-salaires
	•	théorie quantitative et vitesse, modèle de Cagan
Pas de décomposition offre/demande sans hypothèses d’identification explicites. Lien F14.7 pour la mesure.
15.5
Marché du travail
	•	taux de chômage, d’activité, sous-emploi
	•	coût salarial unitaire (ULC)
	•	tension v/u
	•	chômage d’équilibre u* = s/(s + f)
	•	loi d’Okun (différences ou écart)
	•	courbe de Beveridge
	•	fonction d’appariement (Cobb-Douglas)
	•	NAIRU / NAWRU (Kalman F11.7)
	•	courbe de Phillips des salaires
	•	hystérèse
Propriétaire de la NAIRU.
15.6
Demande agrégée et multiplicateurs
	•	multiplicateur keynésien simple 1/(1 − c(1 − t) + m)
	•	consommation (revenu permanent, cycle de vie, équation d’Euler)
	•	investissement (Q de Tobin, accélérateur, coût d’usage de Jorgenson)
	•	cycle des stocks
	•	IS-LM, AD-AS
	•	multiplicateurs budgétaires estimés (SVAR Blanchard-Perotti, narratif Romer-Romer, projections locales, dépendance à l’état : borne zéro, sous-emploi)
—
15.7
Modèles macro structurels (phase ultérieure)
—
	•	RBC, DSGE néo-keynésien (Smets-Wouters, estimation bayésienne, log-linéarisation, Blanchard-Kahn / Sims gensys)
	•	HANK, OLG
	•	modèles semi-structurels de banque centrale
	•	grands modèles macroéconométriques
	•	CGE (GTAP)
	•	IAM climat-économie
Contrôles : Blanchard-Kahn, identification, sensibilité aux priors. Outil de scénario conditionnel, pas de prévision courte ; critique de Lucas à documenter.
15.8
Indicateurs conjoncturels
	•	catalogue : PMI / ISM, enquêtes de conjoncture, ZEW, Ifo, production industrielle, ventes de détail, commandes, inscriptions au chômage, permis de construire, consommation d’électricité, données à haute fréquence
	•	transformations standard (m/m, g.a., moyenne 3 mois, z-score)
	•	surprise = réalisé − consensus standardisé
	•	calendrier de publication, révisions
—
Moteur de nowcasting en F12.8.
15.9
Ménages, démographie, retraites
	•	taux de dépendance
	•	taux d’épargne des ménages
	•	ratio de service de la dette
	•	ratio patrimoine/revenu (β = s/g de Piketty comme régime de long terme)
	•	retraites par répartition (taux de cotisation d’équilibre, condition d’Aaron)
	•	projections démographiques (F12.8)
—
15.10
Cycles financiers et déséquilibres
—
	•	écart crédit/PIB (HP unilatéral, λ = 400 000 selon Bâle)
	•	service de la dette
	•	prix des logements rapportés au revenu et aux loyers
	•	indicateurs avancés de crise bancaire (Borio-Drehmann)
	•	tests de bulle explosive (SADF, GSADF de Phillips-Shi-Yu), LPPLS
Liens F14.10 (conditions financières), F16, F17, F19.
15.11
Bibliothèque de bornes de plausibilité
plages de référence sourcées par pays et période : inflation, croissance, chômage, taux d’intérêt réel, croissance nominale potentielle
—
Servent de contrôles aux autres familles (ex. g terminal ≤ croissance nominale potentielle, F3.2). Chaque borne porte sa source et sa date.
F15 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F15-P01
Élevée
15.1
Entrées-sorties avec grands chocs (coefficients fixes)
Pas de substitution : borne haute des effets
Interpréter comme borne ; CGE pour substitution
F15-P02
Élevée
15.1
Utiliser des données non révisées / révisées sans vintage
Révisions importantes
Vintages
F15-P03
Élevée
15.2
PTF comme mesure de l’innovation
Résidu : erreurs de mesure, utilisation de la capacité
Étiqueter ; corriger l’utilisation
F15-P04
Élevée
15.2
Solow comme outil de prévision à court terme
Modèle de long terme
Réserver au long terme
F15-P05
Critique
15.3
Output gap ponctuel comme intrant précis
Révisions importantes (Orphanides-van Norden)
Bande d’incertitude obligatoire
F15-P06
Élevée
15.3
Règle de Sahm comme prévision
Indicateur de déclenchement rétrospectif
Étiqueter signal
F15-P07
Élevée
15.3
Solde structurel avec semi-élasticités non datées
Dépendent du pays et de la période
À sourcer, dater
F15-P08
Élevée
15.4
Décomposition offre/demande sans hypothèses d’identification
Résultats arbitraires
Hypothèses explicites
F15-P09
Élevée
15.4
Courbe de Phillips supposée stable
Pente variable selon le régime
Test de stabilité
F15-P10
Moyenne
15.4
Breakevens lus comme anticipations pures
Primes de risque et de liquidité
Enquêtes en parallèle
F15-P11
Élevée
15.5
Loi d’Okun comme relation stable
Coefficient variable ; reprises sans emploi
Test de stabilité
F15-P12
Moyenne
15.5
NAIRU comme valeur ponctuelle
Incertitude large
Bande d’incertitude
F15-P13
Élevée
15.6
Multiplicateur unique importé d’un autre pays ou époque
Dépendance à l’état
Multiplicateur conditionnel au régime
F15-P14
Élevée
15.6
Multiplicateur statique près du plein emploi
Effet d’éviction
Régime
F15-P15
Élevée
15.7
DSGE comme outil de prévision courte
VAR et DFM le battent souvent
Scénario conditionnel uniquement
F15-P16
Moyenne
15.7
Priors non testés
Résultats dépendants des priors
Sensibilité
F15-P17
Élevée
15.8
Surprise macro non standardisée
Échelles non comparables
Surprise = (réalisé − consensus)/écart-type
F15-P18
Moyenne
15.8
Indicateur conjoncturel utilisé avec date de référence, non de publication
Look-ahead
Calendrier de publication
F15-P19
Élevée
15.9
Ratio β = s/g de Piketty utilisé comme prévision
Régime de long terme
Étiqueter
F15-P20
Élevée
15.10
Écart crédit/PIB à HP bilatéral en temps réel
Biais de fin d’échantillon
HP unilatéral (λ = 400 000)
F15-P21
Critique
15.10
Test de bulle utilisé comme signal de timing
Détecte ex post ; fausses alertes
Étiqueter indicateur, pas timing
F15-P22
Élevée
15.11
Bornes de plausibilité sans source ni date
Contrôle non auditable
Source et date par borne
F15 · Hypothèses testables et contrôles
	•	stabilité des paramètres (Phillips, Okun)
	•	qualité et révisions des données
	•	mesure du potentiel
	•	régime (borne zéro, ouverture)
	•	identification des chocs
F15 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Diagnostic macro d’un pays
Cycle, inflation, travail, extérieur, dettes, probabilité de récession, sans prévision
F15.1–15.10, F17.6, F18
Analyse de l’inflation
Décomposition F14.7, sous-jacente, offre vs demande, anticipations, pass-through, pression salariale, pente de Phillips
F14.7, F15.4, F15.5, F8.8
Scénario de choc et transmission
VAR, multiplicateurs, DSGE, avec intervalles
F11.5, F15.6, F15.7
Datation et probabilité de récession
Probit, Markov-switching, règle de Sahm
F15.3, F11.8, F12.8
F15 · Règles d’attribution et notes
	•	r*, NAIRU, output gap : propriétaires F15.3 / F15.5 ; F11.7 fournit le moteur ; F5.3, F17, F3.2 les appellent.
	•	Entrées-sorties : propriétaire F15.1 ; F18.6 en fait des décompositions de commerce en valeur ajoutée.
	•	Doublon à trancher : probit/logit de récession en F12.8 et F15.3.
	•	Référence erronée à corriger : le filtre HP est appelé par F15.3 et F15.10 (et non par un « F15.12 » inexistant).
Famille 16 — Monnaie et système bancaire
F16 · Carte d’identité
Rubrique
Contenu
Rôle
Mécanique monétaire et bancaire : agrégats, crédit, bilan des banques, solidité et liquidité, stress tests, risque systémique. La décision de politique monétaire relève de F17.
Appelle (amont)
F5 (duration, taux, crédit), F11.6 (cointégration), F12.11 (scénarios), F15 (macro), F19 (stress), F6.6 (stablecoins)
Appelée par (aval)
F2.10, F17.4, F17.9, F19.6, F15.10
Propriétaire de
	•	CET1, LCR, NSFR, RWA, leverage ratio, MDA, IRRBB (16.4)
	•	Impulsion de crédit, pass-through bancaire (16.2)
	•	Agrégats monétaires et bilans de banques centrales (16.1)
	•	Z-score bancaire (16.4)
Contenu
10 sous-domaines · 22 pièges (dont 3 critiques) · 4 moteur(s) N3
F16 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
16.1
Agrégats monétaires et bilans de banques centrales
	•	base monétaire, M1, M2, M3 (définitions propres à chaque zone), contreparties de M3
	•	croissance nominale et réelle
	•	vitesse V = PIB nominal / M
	•	bilan de BC : actif / passif, réserves, réserves excédentaires, taille en % du PIB, facteurs autonomes de liquidité, compte du Trésor et facilité de reprise de liquidité (US : TGA, RRP)
	•	agrégats Divisia (coût d’usage, Törnqvist F14.1)
	•	multiplicateur monétaire m = (1 + c)/(c + r)
—
Contrôles : identité M3 = contreparties, séries à taux de change constants, ajustement des titrisations et reclassements, flux = Δstock − réévaluations − reclassements. Heuristique : « liquidité nette » = actifs de la BC − compte du Trésor − reprises de liquidité (contexte, pas de causalité établie).
16.2
Crédit et transmission par le canal bancaire
	•	croissance du crédit, crédit/PIB
	•	impulsion de crédit (variation du flux rapportée au PIB, Biggs-Mayer-Pick)
	•	ratio de service de la dette (BRI)
	•	enquêtes sur les conditions de crédit (solde net)
	•	taux de rejet, spreads de prêts
	•	pass-through du taux directeur vers taux débiteurs et créditeurs (ARDL / ECM, F11.6)
	•	asymétrie hausse / baisse
	•	durée de fixation des taux et part de dette à taux variable
—
16.3
Taux et marché monétaire
	•	corridor de taux (facilité de dépôt, opération principale, facilité marginale)
	•	€STR, SOFR, fed funds effectif
	•	spreads vs taux directeur
	•	taux réel ex ante et ex post (F1.8)
	•	transition post-Libor (spreads de repli ISDA)
—
Primitives en F5.9 et F5.3.
16.4
Analyse d’une banque (propriétaire des ratios réglementaires)
	•	RWA (standard, IRB, output floor de Bâle III finalisé)
	•	CET1 = CET1/RWA, Tier 1, capital total, leverage ratio, TLAC / MREL
	•	coussins (conservation, contracyclique, G-SIB, pilier 2)
	•	distance au seuil de distribution maximale (MDA)
	•	LCR = HQLA / sorties nettes à 30 jours
	•	NSFR = financement stable disponible / requis
	•	NIM, ROTE, cost-to-income, coût du risque, NPL, taux de couverture, ratio de Texas, loan-to-deposit, fonds propres tangibles
	•	Z-score bancaire z = (ROA + E/A)/σ(ROA)
	•	DuPont bancaire
	•	deposit beta (cumulé, par cycle)
	•	pertes latentes sur titres HTM
	•	part de dépôts non assurés
	•	concentration du financement
	•	IRRBB : EVE et NII-at-risk, six chocs réglementaires (parallèle haut / bas, pentification, aplatissement, court terme haut / bas), duration gap, repricing gap (F5.2)
Formules réglementaires paramétrées par texte, juridiction et version, jamais codées en dur. Seuils et dates à sourcer par juridiction.
16.5
ALM, modèles comportementaux et prix de transfert
—
	•	dépôts non échéancés (noyau stable vs volatil, portefeuille de réplication)
	•	remboursements anticipés
	•	FTP (prix de transfert de fonds)
	•	simulation de NII statique et dynamique
—
16.6
Stress tests bancaires
—
	•	scénario macro (F12.11, F15.7) → modèles satellites (PD / LGD conditionnelles : Wilson, Merton-Vasicek, F5.7) → pertes de crédit → NII projetée → RWA → CET1 post-stress
	•	bilan statique vs dynamique
	•	reverse stress test (F19.9)
Un stress test est une projection conditionnelle, jamais une prévision. Hypothèses exposées dans assumptions.
16.7
Risque systémique et contagion
—
	•	CoVaR / ΔCoVaR, MES, SRISK
	•	réseau interbancaire (Eisenberg-Noe, DebtRank)
	•	ventes forcées (fire sales)
	•	indice de stress systémique de type CISS
	•	score G-SIB (taille, interconnexion, substituabilité, complexité, activité transfrontalière)
	•	absorption ratio (F9.8)
Indicateurs de vulnérabilité, pas des prévisions de crise.
16.8
Runs et fragilité du financement
—
	•	cadre de Diamond-Dybvig (équilibres multiples)
	•	indicateurs de fuite de dépôts à haute fréquence
	•	concentration des déposants
	•	fonds monétaires (seuils d’actifs liquides, mars 2020)
—
16.9
Paiements, monnaie numérique, stablecoins (périmètre à valider)
—
	•	substitution dépôts → CBDC (scénarios de plafonds de détention)
	•	stablecoins comme passif de réserve (F6.6)
	•	volumes de systèmes de paiement
Présenté comme scénarios.
16.10
Monnaie et prix à long terme
—
	•	demande de monnaie M/P = f(y, i) (cointégration, F11.6)
	•	seigneuriage = Δbase/P, taxe d’inflation
	•	Baumol-Tobin
	•	effet Fisher empirique
	•	taux naturel de Wicksell
Cagan en F15.4.
F16 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F16-P01
Élevée
16.1
Multiplicateur monétaire comme mécanisme causal en régime de réserves abondantes
La monnaie est largement endogène
Étiqueter ; réserver au régime de réserves rares
F16-P02
Élevée
16.1
Théorie quantitative MV = PT comme prévision à court terme
V instable
Heuristique
F16-P03
Élevée
16.1
Agrégats non corrigés des titrisations, reclassements, change
Flux ≠ variation de stock
Flux = Δstock − réévaluations − reclassements ; taux de change constants
F16-P04
Moyenne
16.1
« Liquidité nette » lue comme relation causale
Indicateur de contexte
Étiqueter heuristique
F16-P05
Élevée
16.1
Définitions M1/M2/M3 mélangées entre zones
Non comparables
Définition par zone
F16-P06
Élevée
16.2
Écart crédit/PIB à filtre HP bilatéral en temps réel
Biais de fin d’échantillon
Version unilatérale (F15.10)
F16-P07
Moyenne
16.2
Pass-through supposé symétrique
Asymétrie hausse / baisse
ARDL / ECM asymétrique
F16-P08
Élevée
16.3
Spreads de repli post-Libor appliqués sans vérifier le contrat
Contrats hérités
Paramétrage par contrat
F16-P09
Critique
16.4
Formules réglementaires codées en dur
Elles changent par texte, juridiction, version
Paramétrage par texte / juridiction / version
F16-P10
Élevée
16.4
Ratios industriels (BFR, dette nette / EBITDA) sur une banque
Invalides pour établissements financiers
Ratios bancaires ; F16.4
F16-P11
Élevée
16.4
CAMELS utilisé comme calcul
Notation supervisée confidentielle
Proxys publics seulement
F16-P12
Critique
16.4
Fonds propres comptables pris pour fonds propres économiques
Pertes latentes HTM, dépôts non assurés (SVB 2023)
Mark-to-market HTM ; dépôts non assurés ; concentration du financement
F16-P13
Élevée
16.4
CET1 phasé et fully loaded mélangés
Écarts significatifs
Version explicite
F16-P14
Moyenne
16.4
LCR / NSFR comparés entre juridictions sans calibrage
HQLA et taux d’écoulement diffèrent
Paramètres par juridiction
F16-P15
Élevée
16.4
IRRBB avec choc parallèle seulement
Ignore pentification et courts taux
Six chocs réglementaires
F16-P16
Critique
16.5
Modèle comportemental calibré sur cycle de taux bas appliqué à une remontée rapide
Deposit beta sous-estimé
Stress de remontée ; recalibrage
F16-P17
Élevée
16.6
Stress test lu comme prévision
Projection conditionnelle
Hypothèses dans assumptions
F16-P18
Moyenne
16.6
Sensibilité des RWA ignorée
CET1 post-stress faussé
Modéliser les RWA
F16-P19
Élevée
16.7
CoVaR / SRISK comme prévisions de crise
Sensibles à la fenêtre et aux données de réseau
Indicateurs de vulnérabilité ; sensibilité
F16-P20
Élevée
16.8
Modèle de run chiffré en probabilité
Équilibres multiples, non prédictible
Aucune probabilité
F16-P21
Moyenne
16.9
Scénarios CBDC présentés comme prévisions
Scénarios
Étiquette
F16-P22
Élevée
16.10
Demande de monnaie estimée en niveaux sans cointégration
Régression fallacieuse
F11.6
F16 · Hypothèses testables et contrôles
	•	stabilité de la demande de monnaie
	•	régime de réserves (rares ou abondantes)
	•	cohérence des définitions entre juridictions
	•	qualité des données de bilan (périmètre, consolidation)
	•	stabilité des betas de dépôts
F16 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Diagnostic d’une banque
Solvabilité, liquidité, rentabilité, qualité des actifs, sensibilité aux taux, concentration du financement
F16.4, F16.5, F5.2, F2.10
Analyse monétaire et du crédit d’une zone
Agrégats, impulsion de crédit, pass-through, conditions
F16.1–16.3, F11.6, F15.10
Stress test bancaire
Scénario → satellites → pertes → NII → RWA → CET1
F16.6, F12.11, F5.7, F19.9
Suivi de la liquidité du système
Heuristique de liquidité nette, corridor, repo
F16.1, F16.3, F5.9
F16 · Règles d’attribution et notes
	•	CET1, LCR, NSFR, RWA, leverage ratio : propriétaire F16.4 ; F2.10 les appelle.
	•	Stress tests : méthodologie des scénarios F12.11 ; agrégation et plausibilité F19.9 ; application bancaire F16.6.
	•	Stablecoins : propriétaire F6.6 ; F16.9 les appelle.
Famille 17 — Politiques économiques et monétaires
F17 · Carte d’identité
Rubrique
Contenu
Rôle
Applique les outils de F15 et F16 à la décision de politique publique. Principe : distinguer ce que la politique fait (règle, décision), ce que les marchés anticipent et ce que l’économie réagit (transmission). Chaque évaluation de politique porte son problème d’identification : la politique réagit à l’économie.
Appelle (amont)
F15.3 et F11.7 (r*, π*, output gap), F5.3 / F5.9 (ACM, OIS), F13.1 / F13.2, F15.6, F11.5, F11.9
Appelée par (aval)
F5.8, F18.8, F5.9, F15, F8
Propriétaire de
	•	Règle de Taylor, shadow rate (17.1)
	•	Probabilités de décision implicites (17.2)
	•	Dynamique de la dette publique, DSA, solde primaire stabilisant (17.6)
	•	Évaluation de mesures budgétaires (17.7)
Contenu
11 sous-domaines · 20 pièges (dont 2 critiques) · 4 moteur(s) N3
F17 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
17.1
Règles de politique monétaire (propriétaire)
	•	Taylor (1993) i = r* + π + 0,5(π − π*) + 0,5·écart de production
	•	variantes (coefficient 1 sur l’écart, inertielle avec lissage ρ, en chômage, Mankiw, Orphanides en temps réel)
	•	écart observé − règle
	•	principe de Taylor (coefficient sur l’inflation > 1)
	•	shadow rate (Wu-Xia, Krippner)
—
Intrants r*, π*, output gap (F15.3, F11.7) : bande d’incertitude obligatoire.
17.2
Anticipations de taux et surprises
	•	probabilité de mouvement p = (taux implicite − taux actuel)/(taux après mouvement − taux actuel), via OIS et futures avec ajustement de convexité (F5.9)
	•	chemin implicite, enquêtes (primary dealers, dots, SPF)
	•	surprises haute fréquence (Kuttner, Gürkaynak-Sack-Swanson : facteurs « taux cible » et « trajectoire »)
	•	études d’événements (F4.10)
—
17.3
QE, QT, forward guidance
—
	•	décomposition de l’effet d’annonce (signalement, portefeuille, prime de terme via ACM F5.3, liquidité)
	•	effet par tranche de 100 Md ou en % du PIB (à sourcer)
	•	QT (rythme, plafonds, effet sur réserves et marché monétaire, F16.1)
	•	YCC
—
17.4
Transmission de la politique monétaire
—
	•	SVAR (Cholesky, signes)
	•	VAR à instrument externe (Gertler-Karadi)
	•	narratif (Romer-Romer)
	•	projections locales (F11.5)
	•	canaux (taux, crédit, change F8, prix d’actifs, anticipations)
	•	asymétrie hausse / baisse
	•	price puzzle (test de signe)
	•	délais
Contrôles : signe et plage plausibles, rupture avant / après 2008 (F11.8), intervalles sur les IRF.
17.5
Régimes de politique monétaire
—
	•	ciblage d’inflation, ciblage du niveau des prix, AIT
	•	ancrage de change, caisse d’émission, dollarisation
	•	taux négatifs et plancher effectif
	•	ancrage des anticipations
	•	comparaison de règles par fonction de perte L = Var(π) + λ·Var(écart)
	•	frontière de Taylor
	•	engagement vs discrétion (F15.7)
Classification des régimes de change en F8.8.
17.6
Finances publiques et soutenabilité (propriétaire)
	•	solde primaire
	•	solde structurel (ajusté du cycle, F15.3)
	•	impulsion budgétaire
	•	dette brute et nette (Maastricht vs SEC)
	•	taux d’intérêt implicite
	•	durée moyenne résiduelle, profil d’échéances, besoins bruts de financement
	•	dynamique de la dette d(t+1) = ((1 + r)/(1 + g))·d(t) − pb(t+1) + ajustement stock-flux
	•	solde primaire stabilisant pb* = ((r − g)/(1 + g))·d
	•	DSA (scénario de base, chocs sur croissance, taux, change, solde primaire, passifs contingents, fan chart)
	•	DSA stochastique (VAR + Monte Carlo)
	•	fonction de réaction fiscale de Bohn
	•	fatigue fiscale et espace budgétaire (Ghosh et al.)
	•	indicateurs S1 / S2
	•	comptabilité générationnelle
r = taux effectif moyen (intérêts / dette de la période précédente). Appelé par F5.8 et F18.8.
17.7
Mesures budgétaires et évaluation
—
	•	coût net d’une mesure (coût brut − retours fiscaux induits)
	•	multiplicateurs de F15.6 selon l’état de l’économie
	•	élasticité des recettes au PIB
	•	taux marginal et moyen effectif d’imposition
	•	progressivité (Kakwani, Reynolds-Smolensky)
	•	METR / EATR
	•	microsimulation de réformes
	•	incidence (F13.1)
	•	évaluation ex post (DiD, contrôle synthétique F11.9)
—
17.8
Change, réserves, contrôle des capitaux (usages)
—
	•	adéquation des réserves (ARA, Greenspan-Guidotti)
	•	coût de portage des réserves
	•	interventions stérilisées vs non stérilisées
	•	indice de Chinn-Ito
	•	trilemme
Outils en F8.8.
17.9
Politique macroprudentielle
—
	•	coussin contracyclique (écart crédit/PIB, F15.10)
	•	plafonds de LTV / DTI / DSTI
	•	calibrage coût-bénéfice des exigences de capital
	•	décalages d’effet
—
17.10
Politiques de l’offre, sociales, climatiques (périmètre à valider)
—
	•	salaire minimum (F13.9)
	•	assurance chômage optimale (Baily-Chetty)
	•	réformes de retraite (F15.9)
	•	politique de concurrence (F13.5)
	•	tarification du carbone et coût marginal d’abattement (F13.8)
	•	analyse coût-bénéfice (F13.8)
—
17.11
Indices d’orientation et incertitude
	•	écart du taux directeur à r*
	•	orientation budgétaire (impulsion)
	•	conditions financières (F14.10)
	•	indices d’incertitude de politique économique et de « ton » des communications
—
À étiqueter heuristiques, sensibilité publiée.
F17 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F17-P01
Critique
17.1
Règle de Taylor comme prédiction de la décision
Aucune banque centrale ne l’applique mécaniquement
Comparaison règle / marché / consensus ; bandes
F17-P02
Élevée
17.1
Output gap ponctuel sans bande
Révisions fortes
Bande d’incertitude
F17-P03
Élevée
17.1
Règle linéaire à la borne zéro sans shadow rate
Taux négatif irréalisable
Shadow rate
F17-P04
Moyenne
17.1
Coefficient sur l’inflation ≤ 1
Indétermination (principe de Taylor)
Contrôle de déterminacy
F17-P05
Élevée
17.2
Probabilités implicites lues comme probabilités réelles
Primes de risque et de liquidité
Mention explicite ; convexité
F17-P06
Élevée
17.3
Fenêtre d’un jour pour l’effet d’une annonce
Contamination par d’autres nouvelles
Fenêtres étroites ; facteurs
F17-P07
Élevée
17.3
Extrapolation linéaire d’effets estimés sur un autre régime
Non-linéarité
Régime dans l’entrée
F17-P08
Élevée
17.4
Élasticités estimées 1980-2008 comme constantes
Rupture
Test de stabilité (F11.8)
F17-P09
Moyenne
17.4
Price puzzle ignoré
Identification incorrecte
Test de signe
F17-P10
Élevée
17.5
Comparer des régimes sans fonction de perte explicite
Arbitraire
L explicite
F17-P11
Critique
17.6
Taux de marché sans risque dans la dynamique de la dette
Doit être le taux effectif moyen
Taux implicite = intérêts / dette(t−1)
F17-P12
Élevée
17.6
Trajectoire à 30 ans à un seul point
Fausse précision
Bande ; DSA stochastique
F17-P13
Élevée
17.6
r − g < 0 lu comme « dette gratuite »
Le risque de r − g et le refinancement demeurent
Scénarios de retournement
F17-P14
Élevée
17.6
DSA de pays émergent à dette en devises sans choc de change
Risque principal omis
Choc de change
F17-P15
Moyenne
17.6
Scénarios mêlant nominal et réel
Incohérence
Cohérence nominal / réel
F17-P16
Élevée
17.7
Calcul purement statique pour une réforme à forte élasticité comportementale
Sous-estime la réponse
Microsimulation + élasticité du revenu imposable
F17-P17
Élevée
17.7
« Dynamic scoring » sans modèle explicite
Non auditable
Modèle explicite
F17-P18
Moyenne
17.8
Interventions stérilisées et non stérilisées confondues
Effets différents
Distinguer
F17-P19
Moyenne
17.9
Calibrage macroprudentiel sans coût-bénéfice sourcé
Paramètres arbitraires
À sourcer
F17-P20
Élevée
17.11
Indices d’incertitude / ton présentés comme mesures objectives
Heuristiques
Sensibilité publiée
F17 · Hypothèses testables et contrôles
	•	stabilité des coefficients de réaction
	•	validité de r* et des écarts de production
	•	déterminacy
	•	exogénéité (la politique répond à l’économie, d’où identification)
	•	régime en vigueur (borne zéro, change fixe)
	•	qualité des données temps réel
F17 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Analyse de la politique monétaire d’une zone
Règle de Taylor avec bandes, anticipations de marché, orientation, divergence entre règle, marché et consensus
F17.1, F17.2, F15.3, F5.9
Soutenabilité de la dette publique
DSA déterministe et stochastique, chocs, espace budgétaire
F17.6, F11.5, F12.9
Évaluation d’une mesure budgétaire ou d’une réforme
Coût net, multiplicateur selon régime, incidence, coût-bénéfice
F17.7, F15.6, F13.1, F13.8
Analyse d’un événement de banque centrale
Surprise, réaction de marché, transmission estimée
F17.2, F17.4, F4.10
F17 · Règles d’attribution et notes
	•	Règle de Taylor, shadow rate, probabilités de décision implicites : propriétaire F17.
	•	Dynamique de la dette publique : propriétaire F17.6 ; la dynamique du NIIP (F18.8) en réutilise la même forme.
	•	Frontière F13.8 / F17.7 pour l’évaluation de politiques : à trancher.
Famille 18 — Commerce international
F18 · Carte d’identité
Rubrique
Contenu
Rôle
Flux de biens, de services et de capitaux entre pays. Change et PPA en F8 et F14.9, élasticités en F13.2, entrées-sorties en F15.1.
Appelle (amont)
F8 (change), F13.2 (élasticités), F14.9 (termes de l’échange, PPA), F15.1 (entrées-sorties), F17.6 (forme de la dynamique de dette), F10.6 / F11.9 (PPML, DiD)
Appelée par (aval)
F8.8, F15, F17, F19.14
Propriétaire de
	•	Balance des paiements et NIIP (18.1)
	•	Modèles de gravité, PPML (18.4)
	•	Protection effective de Corden (18.5)
	•	Commerce en valeur ajoutée, MRIO (18.6)
	•	Incoterms, règles d’origine, coût rendu (18.9)
Contenu
12 sous-domaines · 23 pièges (dont 1 critiques) · 4 moteur(s) N3
F18 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
18.1
Balance des paiements et comptes extérieurs
	•	CA = X − M + revenus primaires + secondaires
	•	CA + compte de capital + compte financier + erreurs et omissions = 0
	•	CA = S − I (F15.1)
	•	composition du compte financier (IDE, portefeuille, autres investissements, dérivés, réserves)
	•	convention de signe BPM6 (actifs et passifs en acquisitions nettes)
	•	position extérieure nette (NIIP), dette extérieure brute et nette, service de la dette extérieure, couverture des importations, taux d’ouverture (X + M)/PIB
	•	CA stabilisant le NIIP ≈ NIIP × g/(1 + g)
—
Contrôles : identités, asymétries miroir (cif/fob, réexportations, transit), résidu, révisions.
18.2
Termes de l’échange et compétitivité
	•	termes de l’échange (P_x/P_m, F14.9), en revenu
	•	gain ou perte de revenu réel
	•	REER (F8.3)
	•	coûts salariaux unitaires relatifs (F15.5)
	•	parts de marché à l’export
analyse de parts de marché constantes (CMS) : ΔX = effet croissance du commerce mondial + effet de structure (produits, destinations) + effet de compétitivité
—
18.3
Élasticités du commerce
—
	•	élasticités-prix et revenu des exportations et importations (Houthakker-Magee, ARDL F11.6)
	•	courbe en J
	•	pass-through vers les prix d’importation (F8.8) et monnaie de facturation dominante (Gopinath)
	•	élasticités d’Armington (très variables selon l’agrégation)
Marshall-Lerner appelée depuis F13.2.
18.4
Modèles de gravité
—
	•	forme de base X_ij = G·Y_i·Y_j/D_ij^θ
	•	forme structurelle (résistances multilatérales d’Anderson-van Wincoop, effets fixes exportateur-temps et importateur-temps)
	•	PPML (Santos Silva-Tenreyro)
	•	effets d’accords commerciaux avec effets fixes de paires (Baier-Bergstrand)
	•	effets frontière
	•	élasticité-distance et au coût commercial
Contrôles : proportion de zéros, convergence PPML, séparation parfaite, hétéroscédasticité.
18.5
Politique commerciale : droits, quotas, sanctions
	•	droit moyen simple vs pondéré
	•	protection effective de Corden ERP_j = (t_j − Σ a_ij·t_i)/(1 − Σ a_ij)
	•	équivalent tarifaire d’une barrière non tarifaire
	•	recettes tarifaires, perte sèche
	•	création et détournement de commerce (Viner)
	•	tarif optimal = inverse de l’élasticité de l’offre d’exportation étrangère
	•	incidence d’un droit (part répercutée sur le prix d’importation, DiD F11.9)
	•	équilibre partiel (type SMART)
	•	gains du commerce par statistiques suffisantes (Arkolakis-Costinot-Rodríguez-Clare : gains = λ^(−1/ε) − 1)
	•	modèles structurels (Eaton-Kortum, Caliendo-Parro, hat algebra de Dekle-Eaton-Kortum)
	•	CGE (F15.7)
	•	sanctions : DiD ou contrôle synthétique, contournement par pays tiers
Contrôles : sensibilité aux élasticités d’Armington, cohérence avec la comptabilité nationale.
18.6
Chaînes de valeur mondiales
	•	dépendance à un fournisseur (HHI par produit et pays)
	•	indicateurs de tensions logistiques (type GSCPI, coûts de fret conteneur)
	•	tableaux MRIO (ICIO, WIOD, EORA, GTAP : à sourcer)
	•	commerce en valeur ajoutée (décomposition de Koopman-Wang-Wei)
	•	participation amont et aval (Hummels-Ishii-Yi)
	•	upstreamness / downstreamness (Antràs et al.)
	•	propagation d’un choc d’offre (Leontief, Ghosh, F15.1)
—
18.7
Spécialisation et sophistication
	•	avantage comparatif révélé (Balassa, RSCA)
	•	indice de Lafay
	•	Grubel-Lloyd GL = 1 − ∣X − M∣/(X + M)
	•	HHI d’exportations
	•	similarité de Finger-Kreinin
	•	indices de complexité économique (ECI / PCI par vecteur propre)
	•	« product space »
Composites à publier avec leur sensibilité (F14.10) : heuristiques.
18.8
Soutenabilité extérieure et crises
—
	•	dynamique du NIIP (même forme que F17.6 avec effets de valorisation et de change)
	•	DSA extérieure
	•	ratios de vulnérabilité (réserves/dette courte, réserves/importations, ARA F8.8)
	•	signaux avancés (Kaminsky-Lizondo-Reinhart, ratio bruit/signal)
	•	probit / logit de crise
	•	sudden stops
	•	péché originel (Eichengreen-Hausmann)
	•	effets de bilan
	•	cycle financier mondial (Miranda-Agrippino-Rey)
	•	spreads souverains (F5.6, F5.8)
—
18.9
Coûts du commerce, douane, logistique
	•	Incoterms 2020 (EXW, FCA, FAS, FOB, CFR, CIF, CPT, CIP, DAP, DPU, DDP)
	•	conversion FOB ↔ CIF
	•	coût rendu = prix FOB + fret + assurance + droits + taxes + frais
	•	droits ad valorem, spécifiques, mixtes
	•	valeur en douane
	•	règles d’origine (RVC = (VT − VNM)/VT, changement de position tarifaire, minimis)
	•	concordances du Système harmonisé entre révisions
	•	marge de dumping (valeur normale vs prix à l’export)
—
Contrôles : version du SH, unités (poids net / brut), valorisation FOB / CIF, valeur unitaire ≠ prix (F14.2).
18.10
Entreprise exportatrice et change
—
	•	exposition transactionnelle et économique (F8.7)
	•	sensibilité de la marge à une variation de change
	•	devise de facturation
	•	pricing-to-market
	•	couverture naturelle
	•	point mort en devise (F2.8)
—
18.11
Fiscalité internationale (périmètre à valider)
—
	•	prix de transfert (CUP, prix de revente, coût majoré, TNMM, intervalle interquartile)
	•	Pilier 2 (taux effectif par juridiction, impôt complémentaire = (15 % − ETR) × bénéfice excédentaire)
—
18.12
Données et conventions
—
	•	Comtrade, données harmonisées type BACI (réconciliation des asymétries), Comext, statistiques de balance des paiements
	•	concordances SH, commerce général vs spécial, réexportations (Hong Kong, Pays-Bas), commerce de transformation, services (modes GATS)
Toute série commerciale porte version du SH, valorisation (FOB / CIF), source (déclarant ou partenaire) et périmètre.
F18 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F18-P01
Élevée
18.1
Déficit du CA seul comme signal de crise
La composition du financement compte (IDE vs dette courte)
Analyser la composition du compte financier
F18-P02
Élevée
18.1
Convention de signe BPM6 non figée
Signes inversés
Convention unique
F18-P03
Élevée
18.1
Asymétries miroir ignorées
cif / fob, réexportations, transit
Réconciliation de type BACI
F18-P04
Élevée
18.2
Termes de l’échange calculés sur valeurs unitaires
Biais de qualité et de mix
Indices de prix (F14.9)
F18-P05
Élevée
18.3
Élasticités agrégées pour un produit précis
Hétérogénéité
Niveau d’agrégation adapté
F18-P06
Élevée
18.3
Devise de facturation ignorée
Pass-through mal estimé
Dominant currency pricing
F18-P07
Critique
18.4
OLS log-linéaire en supprimant les zéros
Biais de sélection
PPML
F18-P08
Élevée
18.4
Gravité sans termes multilatéraux
Biais
Effets fixes exportateur-temps / importateur-temps
F18-P09
Élevée
18.4
Effet d’un accord estimé en coupe
Endogénéité
Effets fixes de paires
F18-P10
Élevée
18.5
Droit moyen simple comme mesure de protection
Les droits prohibitifs ont un poids nul
Pondération ; protection effective
F18-P11
Élevée
18.5
Équilibre partiel pour un droit imposé par un grand pays
Effets de termes de l’échange
Modèle structurel ou CGE
F18-P12
Élevée
18.5
Résultat CGE sans sensibilité
Premier moteur de variation : élasticités d’Armington
Sensibilité obligatoire
F18-P13
Moyenne
18.5
Sanctions : contournement par pays tiers ignoré
Effet surestimé
Données de pays tiers
F18-P14
Élevée
18.6
Commerce en valeur brute pour attribuer la valeur ajoutée
Doubles comptages
MRIO, Koopman-Wang-Wei
F18-P15
Élevée
18.6
Leontief pour de grands chocs
Coefficients fixes : borne haute des effets
Interpréter comme borne
F18-P16
Moyenne
18.7
ECI / PCI présentés comme mesures objectives
Heuristiques
Sensibilité publiée
F18-P17
Élevée
18.8
Signal d’alerte précoce lu comme prévision datée
Rapport bruit / signal
Étiqueter
F18-P18
Élevée
18.9
Version du SH non précisée
Concordances entre révisions
Version dans l’entrée
F18-P19
Élevée
18.9
Valorisation FOB et CIF mélangées
Écarts de fret et assurance
Conversion explicite
F18-P20
Moyenne
18.9
Valeur unitaire lue comme prix
Pas de contrôle de qualité
Signaler
F18-P21
Moyenne
18.11
Seuil Pilier 2 de 15 % codé en dur
Paramètre juridique
Paramétrer et dater
F18-P22
Élevée
18.12
Série commerciale sans version SH, valorisation, source, périmètre
Non traçable
Quatre attributs obligatoires
F18-P23
Élevée
18.12
Commerce général et spécial confondus ; réexportations (Hong Kong, Pays-Bas)
Doubles comptes
Distinguer les régimes
F18 · Hypothèses testables et contrôles
	•	endogénéité des politiques commerciales
	•	stabilité des élasticités
	•	qualité des données miroirs
	•	absence de réexportation
	•	représentativité des valeurs unitaires
	•	décalages temporels (courbe en J)
F18 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Diagnostic du commerce extérieur d’un pays
Balance, termes de l’échange, parts de marché, structure, partenaires, gravité potentiel vs réel
F18.1, F18.2, F18.4, F18.7
Impact d’une mesure commerciale
Droits, sanctions : équilibre partiel, incidence, détournement, sensibilité Armington
F18.5, F13.2, F11.9
Risque de chaîne d’approvisionnement
Dépendances, concentration, propagation par entrées-sorties
F18.6, F15.1
Soutenabilité extérieure d’un pays
NIIP, CA stabilisant, réserves, signaux
F18.8, F17.6, F8.8
F18 · Règles d’attribution et notes
	•	Marshall-Lerner : propriétaire F13.2.
	•	Entrées-sorties : propriétaire F15.1 ; F18.6 en fait des décompositions de commerce en valeur ajoutée.
	•	Dynamique de la dette : propriétaire F17.6 ; la dynamique du NIIP en réutilise la même forme.
Famille 19 — Risque et robustesse
F19 · Carte d’identité
Rubrique
Contenu
Rôle
Deux blocs. Bloc A : risque financier (mesures, calcul, backtest, stress, agrégation). Bloc B : robustesse des résultats d’AQE eux-mêmes (sensibilité, stabilité, accord entre méthodes, tests de propriétés, erreurs typées) : c’est ce bloc qui rend le moteur vérifiable.
Appelle (amont)
F1.7 (grecs), F4.7 (liquidité), F5 (DV01, CS01, crédit), F10.2 (copules, EVT), F11.4 (GARCH), F12.9 (Monte Carlo), F12.11, F13.6 (Shapley), F16.4 (LCR, NSFR), F20 (reverse stress)
Appelée par (aval)
F4, F6, F9, F11.4 (VaR, ES, drawdown, backtests) ; toutes les familles (robustesse, tests de propriétés, codes d’erreur)
Propriétaire de
	•	VaR, ES, drawdown, contributions au risque de queue (19.2–19.5)
	•	Backtesting des mesures de risque (19.4)
	•	Robustesse, score de fiabilité, confidence_status (19.11)
	•	Tests de vérification, golden tests (19.12)
	•	Codes de refus typés (19.13)
Contenu
14 sous-domaines · 31 pièges (dont 4 critiques) · 5 moteur(s) N3
F19 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
19.1
Bloc A — Taxonomie et cadre
—
	•	types de risque (marché, crédit, liquidité, contrepartie, opérationnel, modèle, concentration, taux du portefeuille bancaire, climat)
	•	risque vs incertitude de Knight
	•	perte attendue vs inattendue
	•	facteurs de risque et mapping des positions
	•	horizon et niveau de confiance
	•	périmètre (trading book vs banking book), devise de reporting
—
19.2
Bloc A — Mesures de risque
	•	écart-type, semi-variance
	•	drawdown (maximum, durée, Ulcer, CDaR)
	•	VaR
	•	ES (CVaR)
	•	mesures spectrales
	•	VaR de Cornish-Fisher (plage de validité en asymétrie et kurtosis)
	•	expectiles
—
Cohérence d’Artzner : la VaR n’est pas sous-additive en général, l’ES l’est. Règle AQE : l’ES est la mesure principale ; la VaR est rapportée mais jamais agrégée par addition.
19.3
Bloc A — Calcul de VaR et d’ES
VaR ajustée de la liquidité (Bangia et al., demi-spread, F4.7)
	•	historique (fenêtre, pondération de type BRW)
	•	simulation historique filtrée (GARCH F11.4 + bootstrap des résidus)
	•	paramétrique (delta-normal, EWMA RiskMetrics, t-Student)
	•	Monte Carlo avec réévaluation complète (F12.9)
	•	delta-gamma
	•	EVT / POT (F10.2)
	•	copules (F10.2)
Contrôles : taille d’échantillon vs niveau de confiance, cohérence de l’horizon, horizon de liquidation.
19.4
Bloc A — Backtesting des mesures de risque (propriétaire)
—
	•	Kupiec (couverture inconditionnelle)
	•	Christoffersen (indépendance + couverture conditionnelle)
	•	tests de durée
	•	Dynamic Quantile (Engle-Manganelli)
	•	backtest d’ES (Acerbi-Székely, McNeil-Frey)
	•	perte FZ (scoring conjoint VaR-ES)
	•	comparaison de modèles (Giacomini-White, MCS)
	•	traffic light de Bâle (vert / jaune / rouge selon le nombre d’exceptions sur 250 jours)
	•	P&L hypothétique vs réel
Tout modèle de risque est rapporté avec résultats de backtest et puissance du test.
19.5
Bloc A — Sensibilités et attribution du risque
	•	grecs de portefeuille (F1.7)
	•	DV01 / CS01 (F5.2, F5.6)
	•	expositions factorielles (F4.5, F9.1)
	•	décomposition d’Euler : VaR marginale, par composante, incrémentale
	•	contributions à l’ES (espérance conditionnelle, Tasche)
	•	risque diversifié vs non diversifié, actif vs absolu, ex ante vs ex post, facteur vs spécifique
—
19.6
Bloc A — Risque de liquidité
	•	jours de liquidation = position / (participation × ADV) (F4.7)
	•	coût de liquidation sous stress (spreads élargis, impact en racine carrée)
	•	exposition aux appels de marge
	•	LCR / NSFR (appelés depuis F16.4)
	•	liquidité des fonds ouverts (rachats probables vs actifs liquidables à 1, 5, 20 jours, swing pricing)
	•	spirales de liquidité (Brunnermeier-Pedersen) : heuristique
—
19.7
Bloc A — Crédit de portefeuille et contrepartie
—
	•	VaR de crédit et capital économique (Vasicek ASRF, CreditMetrics, CreditRisk+ : F5.7)
	•	ajustement de granularité (Gordy)
	•	concentration (HHI nominatif, grands risques)
	•	contrepartie : EE, EPE, PFE, netting, collatéral et période de marge à risque
	•	CVA (unilatérale ≈ (1 − R)·Σ EE(tᵢ)·PD marginale(tᵢ))
	•	wrong-way risk
	•	SA-CCR
—
19.8
Bloc A — Risque opérationnel, de modèle et de données
—
	•	opérationnel : LDA (fréquence × sévérité, queues par GPD, capital par Monte Carlo), approche standard de Bâle III
	•	modèle : inventaire et hiérarchisation, validation indépendante (type SR 11-7), incertitude de modèle (spread entre modèles, réserve de modèle, valorisation prudente)
	•	données : qualité (F10.10), dérive (PSI, F10.12)
	•	cyber (périmètre à valider) : FAIR
—
19.9
Bloc A — Stress tests et scénarios (agrégation)
—
	•	scénarios historiques rejoués
	•	scénarios hypothétiques (taux, actions, spreads, change)
	•	scénarios cohérents (propagation des chocs via la covariance conditionnelle)
	•	plausibilité (Mahalanobis ou contrainte entropique)
	•	reverse stress test (résolution F20)
	•	scénarios climatiques (type NGFS, périmètre à valider)
Un stress n’est pas une prévision et ne porte pas de probabilité implicite, sauf si explicitée.
19.10
Bloc A — Agrégation et allocation du capital
—
	•	agrégation par matrice de corrélation (type formule standard de Solvabilité II)
	•	par copules
	•	par simulation de bout en bout (F12.9)
	•	bornes de Fréchet et VaR de pire cas
	•	bénéfice de diversification
	•	allocation par Euler ou Shapley (F13.6)
	•	RAROC = (revenus − coûts − perte attendue) / capital économique
—
19.11
Bloc B — Robustesse d’un résultat
—
	•	sensibilité locale (dérivées, tornado) et globale (Sobol, Morris, PAWN, F12.11)
	•	propagation d’incertitude des intrants (Monte Carlo, arithmétique d’intervalles)
	•	stabilité (jackknife, bootstrap, sous-périodes glissantes)
	•	dispersion entre méthodes (écart DCF / multiples / patrimonial, F3.10)
	•	tests de rupture (F11.8), bornes de plausibilité (F15.11)
	•	score de fiabilité discret {élevé, moyen, faible, non calculable} avec motifs
Publié avec ses composantes ; jamais résumé en un seul chiffre. Ajoute à l’enveloppe les champs robustness et confidence_status.
19.12
Bloc B — Tests de vérification du code et des formules
—
	•	cas de référence (golden tests)
	•	tests de propriétés (monotonie, homogénéité, invariance d’échelle et d’unité, symétries, cas limites : Gordon g → 0, annuité r → 0)
	•	tests différentiels (deux implémentations indépendantes, formules fermées, outils de référence)
	•	convergence numérique (pas de temps, nombre de chemins, F12.13)
	•	conditionnement (F10.8)
	•	non-régression après changement de version (F10.11)
	•	surveillance en production (dérive des entrées, erreurs de prévision F12.6)
—
19.13
Bloc B — Cas dégénérés et erreurs typées
	•	dénominateurs nuls ou négatifs
	•	NaN / ∞, dépassements
	•	arrondis (décimal vs flottant pour les montants)
	•	années bissextiles et jours fériés
	•	unités (milliers / millions), devise
	•	fréquences d’annualisation
	•	valeur manquante ≠ zéro
codes de refus typés : INPUT_INVALID, PRECONDITION_FAILED, INSUFFICIENT_DATA, NON_CONVERGENCE, OUT_OF_DOMAIN, AMBIGUOUS_INPUT (cause + méthode alternative éventuelle)
Échec explicite, jamais de repli silencieux.
19.14
Risques émergents (périmètre à valider)
—
	•	climat (transition, physique : WACI F9.9, prix du carbone F13.8, actifs échoués F3.7)
	•	géopolitique (indices de risque géopolitique : heuristiques)
	•	cyber
	•	dépendance à un fournisseur (F18.6)
—
F19 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F19-P01
Élevée
19.2
Écart-type pour des profils asymétriques (options, queues)
Ne capte pas le risque de queue
ES, mesures de queue
F19-P02
Critique
19.2
VaR agrégée par addition
La VaR n’est pas sous-additive
ES principale ; VaR jamais additionnée
F19-P03
Moyenne
19.2
Drawdown maximum comme seule mesure
Dépend de l’historique
Compléter par durée, CDaR, ES
F19-P04
Élevée
19.2
VaR gaussienne sur actifs à queues épaisses
Sous-estime la queue
Student, EVT, simulation filtrée
F19-P05
Élevée
19.2
Cornish-Fisher hors de sa plage de validité
Quantile non monotone
Contrôle asymétrie / kurtosis
F19-P06
Élevée
19.3
VaR historique à fenêtre courte en régime calme
Sous-estime
Pondération BRW, simulation filtrée, stress
F19-P07
Élevée
19.3
Delta-normal sur portefeuille non linéaire
Option : payoff convexe
Delta-gamma ou réévaluation complète
F19-P08
Élevée
19.3
Mise à l’échelle en √T pour options ou données non i.i.d.
Valide seulement sous i.i.d. et positions linéaires
Simulation à l’horizon
F19-P09
Élevée
19.3
VaR 99 % sur 250 jours (environ 2,5 observations de queue)
Estimation très bruitée
Fenêtre plus longue ; EVT
F19-P10
Élevée
19.3
VaR 99,9 % avec peu de chemins
Erreur d’estimation
Nombre de chemins (F12.9)
F19-P11
Élevée
19.4
Kupiec seul
Ignore le clustering des exceptions
Christoffersen, Dynamic Quantile
F19-P12
Élevée
19.4
Petit nombre d’exceptions comme preuve de validité
Puissance faible d’un backtest 99 % sur un an
Rapporter la puissance
F19-P13
Moyenne
19.4
P&L réel contaminé par du trading intrajournalier
Mélange de sources
P&L hypothétique et réel séparés
F19-P14
Moyenne
19.4
Seuils du traffic light de Bâle non datés
Paramètre réglementaire
Source et date
F19-P15
Élevée
19.6
Liquidité moyenne prise pour liquidité de stress
Sous-estime
Spreads élargis, impact
F19-P16
Moyenne
19.6
Spirales de liquidité traitées comme modèle
Heuristique
Étiqueter
F19-P17
Critique
19.7
Copule gaussienne sans test de dépendance de queue
Limites documentées depuis 2008
Sensibilité à la dépendance
F19-P18
Élevée
19.7
CVA sans wrong-way risk
Sous-estime
Intégrer la corrélation exposition-défaut
F19-P19
Élevée
19.8
Modèles non inventoriés ni validés
Risque de modèle
Validation indépendante
F19-P20
Moyenne
19.8
LDA opérationnel sur très peu de pertes
Queue GPD instable
Données externes ; intervalles
F19-P21
Élevée
19.9
Stress test avec probabilité implicite non explicitée
Prévision déguisée
Probabilité explicite ou aucune
F19-P22
Élevée
19.9
Scénarios incohérents (chocs non propagés)
Corrélations ignorées
Covariance conditionnelle
F19-P23
Élevée
19.10
Corrélation moyenne historique pour agréger en crise
Sous-estime
Bornes de Fréchet
F19-P24
Moyenne
19.10
Allocation du capital non additive
Choix de la méthode
Euler ou Shapley, explicité
F19-P25
Critique
19.11
Résultat livré sans robustesse ni confidence_status
Fausse précision
Champs obligatoires dans l’enveloppe
F19-P26
Élevée
19.11
Score de fiabilité résumé en un seul chiffre
Masque les composantes
Composantes publiées
F19-P27
Élevée
19.12
Absence de tests de non-régression
Changement de version silencieux
Golden tests ; non-régression
F19-P28
Critique
19.13
Repli silencieux en cas d’échec
Erreurs masquées
Échec explicite ; codes typés
F19-P29
Élevée
19.13
Flottants pour des montants
Arrondis cumulés
Arithmétique décimale
F19-P30
Élevée
19.13
Valeur manquante traitée comme zéro
Distorsion
NA explicite
F19-P31
Moyenne
19.14
Indices géopolitiques traités comme mesures
Heuristiques
Étiqueter
F19 · Hypothèses testables et contrôles
	•	stationnarité locale des P&L
	•	indépendance des exceptions
	•	nombre d’observations en queue
	•	représentativité des scénarios
	•	stabilité de la dépendance
	•	convergence numérique
F19 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Risque d’un portefeuille
VaR / ES par plusieurs méthodes, backtest, stress, décomposition, liquidité, écarts entre méthodes exposés
F19.2–19.6, F12.9, F10.2
Stress test d’une exposition ou d’un portefeuille
Scénarios historiques, hypothétiques, plausibilité
F19.9, F12.11, F20
Audit de robustesse d’un résultat AQE
Sensibilité, stabilité, accord entre méthodes, statut de confiance
F19.11, F12.11, F11.8, F15.11
Validation d’un modèle de risque
Backtest, diagnostic, comparaison
F19.4, F10.5, F11.10
Risque de contrepartie et de concentration
EE, PFE, CVA, HHI nominatif, grands risques
F19.7, F5.7
F19 · Règles d’attribution et notes
	•	VaR, ES, drawdown, contributions au risque de queue : propriétaire F19 ; F9.1 garde les contributions à la variance.
	•	Protocoles de validation : trois lieux à harmoniser (F4.6 signaux, F12.13 simulateurs, F19.4 mesures de risque).
	•	Stress tests : méthodologie F12.11 ; agrégation et plausibilité F19.9 ; application bancaire F16.6.
Famille 20 — Optimisation et recherche opérationnelle
F20 · Carte d’identité
Rubrique
Contenu
Rôle
Couche de résolution : formule, choisit le solveur, résout, certifie. Les formulations métier (portefeuille, dette, reverse stress) restent dans leur famille ; F20 les exécute. Principe central : un résultat sans certificat n’est pas livré.
Appelle (amont)
F9.3 / F9.4 (formulations), F19.9 (reverse stress), F5.3 (courbes), F10.8 (Higham), F12.9
Appelée par (aval)
F9, F19.9, F5.3, F5.4, F3.1, F2 (capex), F7.10, F13 / F17 (DEA, politique optimale)
Propriétaire de
	•	Solveurs d’optimisation et certificats (20.1, 20.11)
	•	Files d’attente, EOQ, PERT (20.9)
	•	Programmation dynamique et contrôle optimal (20.6)
	•	Optimisation sous incertitude (20.7)
Contenu
11 sous-domaines · 22 pièges (dont 2 critiques) · 5 moteur(s) N3
F20 · Sous-domaines, outils et méthodes
Code
Sous-domaine
Outils N1 (calculs)
Méthodes N2
Règles, contrôles et liens
20.1
Cadre de formulation
—
	•	spécification d’un problème (variables, objectif, contraintes, paramètres)
	•	classification (LP, QP, SOCP, SDP, MILP, MIQP, non linéaire, convexe ou non, déterministe, stochastique, robuste)
	•	reformulations (valeur absolue, max / min, coûts fixes avec big-M, relaxations)
	•	arbre de sélection du solveur : convexité → linéarité → variables entières → taille et creux → solveur et alternatives
Tout résultat porte son statut (optimal, sous-optimal, infaisable, non borné, limite de temps), son certificat (écart d’optimalité, résidus primaux et duaux, KKT) et ses paramètres (tolérances, graine, version du solveur).
20.2
Programmation linéaire et flots
—
	•	simplexe et points intérieurs
	•	dualité et prix d’ombre
	•	analyse de sensibilité
	•	transport, affectation (hongroise)
	•	flot de coût minimal
	•	plus court chemin (Dijkstra, Bellman-Ford)
	•	flot maximal et coupe minimale
	•	mélange et production
	•	régression LAD et quantile via LP (F10.6)
	•	détection d’arbitrage par LP (F1.7)
	•	DEA (méthode F13.4, résolution ici)
	•	dominance stochastique
—
20.3
Programmation quadratique et convexe
—
	•	QP (variance minimale, F9.3)
	•	moindres carrés contraints
	•	SOCP (tracking error, VaR gaussienne)
	•	SDP (projection PSD de Higham, F10.8)
	•	CVaR par LP (Rockafellar-Uryasev)
	•	Lasso / Ridge via formulations convexes (F10.6)
	•	optimisation robuste (ensembles ellipsoïdaux)
	•	robuste distributionnelle (Wasserstein)
	•	projection sur le simplexe
—
20.4
Optimisation non linéaire et globale
—
	•	quasi-Newton (BFGS, L-BFGS), région de confiance, SQP, points intérieurs non linéaires, Levenberg-Marquardt
	•	méthodes sans dérivées (Nelder-Mead, motifs)
	•	globales (multi-start, recuit, évolution différentielle, CMA-ES, optimisation bayésienne, branch-and-bound global)
	•	différentiation automatique vs différences finies, ADMM
	•	calibration de modèles financiers (Heston, SABR, Nelson-Siegel, Hull-White : F5.3, F5.4, F8.6) avec régularisation, multi-start, contrainte de Feller 2κθ ≥ σ², intervalles sur les paramètres
Contrôles : multi-start (même optimum ?), hessienne définie positive, identifiabilité (rang du jacobien), sensibilité aux conditions initiales.
20.5
Optimisation discrète et combinatoire
—
	•	MILP (branch-and-bound, branch-and-cut)
	•	sac à dos, couverture d’ensemble, voyageur de commerce, tournées (VRP)
	•	ordonnancement (job shop, règle de Johnson), emploi du temps
	•	programmation par contraintes (CP-SAT)
	•	programmation dynamique
	•	heuristiques (gloutonnes, recherche locale, tabou, ALNS) avec bornes LP et gap
	•	portefeuille discret : cardinalité, lots minimaux, coûts fixes (MIQP), réplication parcimonieuse, arrondi en lots entiers
—
20.6
Contrôle optimal et programmation dynamique
—
	•	Bellman, HJB (problème de Merton, F9.4)
	•	LQR / LQG
	•	MDP (itération de valeurs et de politiques)
	•	PD stochastique avec grille
	•	approximation par régression (LSM, F12.9)
	•	arrêt optimal (options américaines)
	•	cycle de vie (F9.5, équation d’Euler F13.3)
	•	exécution optimale d’Almgren-Chriss (impact F4.7)
	•	market making (Avellaneda-Stoikov)
	•	contrôle de stocks (s, S)
	•	apprentissage par renforcement : exploratoire
—
20.7
Optimisation sous incertitude
—
	•	programmation stochastique à deux étapes avec recours, multi-étapes
	•	SAA (convergence, taille d’échantillon)
	•	contraintes en probabilité (cas gaussien : μ + z·σ)
	•	robuste à budget d’incertitude (Bertsimas-Sim)
	•	minimax regret
	•	arbres de scénarios (F12.10, F12.11)
	•	VSS = EEV − RP, EVPI (F12.12)
	•	newsvendor Q* = F⁻¹(C_u/(C_u + C_o))
	•	ALM multi-étapes (F9.5)
Contrôles : résultats dans l’échantillon vs hors échantillon (écart d’optimalité de type Mak-Morton-Wood), stabilité d’un jeu de scénarios à l’autre.
20.8
Multi-objectif et décision multicritère
—
	•	frontière de Pareto (poids, ε-contrainte, programmation par buts, NSGA-II)
	•	MCDA : AHP (ratio de cohérence CR < 0,1), TOPSIS, ELECTRE, PROMETHEE, MAUT, avec sensibilité aux poids
	•	allocation équitable (Nash, Shapley F13.6)
—
20.9
Recherche opérationnelle d’entreprise (formules analytiques)
	•	EOQ = √(2DS/H), EPQ, point de commande, stock de sécurité, (s, S)
	•	files d’attente M/M/1 (ρ = λ/μ, L = ρ/(1 − ρ), W = 1/(μ − λ)), M/M/c, Erlang C, dimensionnement par racine carrée
	•	PERT / CPM (durée espérée (a + 4m + b)/6, variance ((b − a)/6)², chemin critique, marges)
	•	sélection de projets sous contrainte budgétaire (ILP, F1.2)
	•	localisation d’installations (p-médiane)
	•	trésorerie (Baumol, Miller-Orr)
	•	programmation de l’émission de dette (F17.6)
—
Propriétaire des formules analytiques ; simulation en F12.12.
20.10
Couche d’interface avec les autres familles
—
	•	F9 : variance minimale (QP), max Sharpe (QP), mean-CVaR (LP), risk parity (formulation convexe de Spinu), diversification maximale, turnover (linéarisation L1), coûts d’impact, tracking error (SOCP), cardinalité (MIQP)
	•	F19 : reverse stress test, capital économique, allocation d’Euler
	•	F5 : ajustement de courbes, calibration de modèles de taux
	•	F3 / F2 : structure de capital optimale, programmation de capex
	•	F7 : couverture à variance minimale, stockage et swing
	•	F13 / F17 : DEA, politique optimale, évaluation de règles
Formulations canoniques que F20 résout, appelées depuis les autres familles.
20.11
Validation, certificats et diagnostic
—
	•	vérification post-solveur indépendante (recalcul de l’objectif et des contraintes hors du solveur)
	•	explication d’infaisabilité (IIS)
	•	détection de non-bornage, dégénérescence, mise à l’échelle, mal-conditionnement
	•	tolérances absolues et relatives, limites de temps
	•	solveur de repli et comparaison de deux solveurs
	•	reproductibilité (graine, threads non déterministes, versions)
Un problème infaisable renvoie les contraintes en conflit, jamais un résultat dégradé sans le dire.
F20 · Pièges et usages à éviter
Réf
Gr.
Sous-dom.
Piège ou usage à éviter
Pourquoi
Parade AQE
F20-P01
Élevée
20.1
Résultat d’optimisation sans statut ni certificat
Non vérifiable
Statut + certificat + paramètres
F20-P02
Élevée
20.2
LP quand les rendements d’échelle non linéaires sont essentiels
Modèle inadapté
Programmation non linéaire
F20-P03
Critique
20.3
QP sur matrice non PSD sans correction
Problème non convexe
Higham ; projection PSD
F20-P04
Élevée
20.3
Optimisation sans régularisation sur intrants bruités
Optimise le bruit (F9.2)
Régularisation
F20-P05
Élevée
20.4
Algorithme local sans multi-start sur problème non convexe
Optimum local
Multi-start
F20-P06
Moyenne
20.4
Métaheuristique alors qu’un problème convexe exact existe
Inutile et moins fiable
Formulation convexe
F20-P07
Moyenne
20.4
Nelder-Mead en dimension élevée
Inefficace
Méthodes à gradient
F20-P08
Élevée
20.4
Calibration sans régularisation ni test d’identifiabilité
Problème mal posé
Régularisation, multi-start, intervalles
F20-P09
Élevée
20.5
Heuristique sans borne quand une garantie d’optimalité est requise
Pas de gap
Relaxation LP, gap
F20-P10
Élevée
20.6
Programmation dynamique en grande dimension sans approximation validée
Malédiction de la dimension
Approximation validée
F20-P11
Élevée
20.6
Contrôle optimal calibré sur modèle erroné sans test de robustesse
Politique fragile
Test de robustesse
F20-P12
Moyenne
20.6
Apprentissage par renforcement présenté comme fiable
Exploratoire
Étiqueter
F20-P13
Élevée
20.7
SAA avec peu de scénarios
Sur-optimisme (malédiction de l’optimiseur de Smith-Winkler)
Plus de scénarios ; évaluation hors échantillon
F20-P14
Élevée
20.7
Absence de comparaison in-sample / out-of-sample
Biais d’optimisation
Écart d’optimalité (Mak-Morton-Wood)
F20-P15
Élevée
20.8
Somme pondérée pour un front non convexe
Points inaccessibles
ε-contrainte, NSGA-II
F20-P16
Élevée
20.8
AHP / TOPSIS sans sensibilité ni inversion de rang documentée
Instabilité
Sensibilité aux poids ; CR < 0,1
F20-P17
Élevée
20.9
EOQ avec demande très incertaine ou prix par paliers sans adaptation
Hypothèses violées
Modèles adaptés
F20-P18
Élevée
20.9
M/M/1 sans ρ < 1 ni test d’exponentialité
Instable ou inadapté
Contrôle ρ ; test (F10.4)
F20-P19
Moyenne
20.9
PERT avec estimations biaisées
Optimisme des estimateurs
Calibrer les estimations
F20-P20
Critique
20.11
Problème infaisable renvoyant un résultat dégradé sans le dire
Résultat faux
Renvoyer l’IIS (contraintes en conflit)
F20-P21
Élevée
20.11
Aucun contrôle indépendant post-solveur
Erreurs de solveur non détectées
Recalcul hors solveur
F20-P22
Moyenne
20.11
Threads non déterministes, graine non fixée
Non reproductible
Fixer et journaliser
F20 · Hypothèses testables et contrôles
	•	convexité (PSD de la matrice, règles DCP)
	•	faisabilité
	•	qualification des contraintes
	•	unicité de l’optimum
	•	échelle des variables
	•	stabilité de la solution aux petites perturbations
F20 · Moteurs N3 candidats
Moteur N3
Contenu et règle d’orchestration
Méthodes et familles appelées
Sélecteur et exécuteur d’optimisation
Spécification → classification → solveur → résolution → certificat → contraintes actives et sensibilité
F20.1–20.11
Allocation de ressources et sélection de projets
ILP sous budget
F20.5, F1.2, F20.9
Planification de l’exécution ou de la liquidation
Almgren-Chriss sous contraintes de liquidité
F20.6, F4.7, F19.6
Calibration de modèle
Multi-start, identifiabilité, régularisation, intervalles
F20.4, F5.4, F8.6
Diagnostic d’infaisabilité
IIS, contraintes en conflit
F20.11
F20 · Règles d’attribution et notes
	•	Solveurs d’optimisation : propriétaire F20 ; F1.10 garde les solveurs de racines (Newton, Brent).
	•	Files d’attente : simulation F12.12, formules analytiques et dimensionnement F20.9.
	•	Formulations métier : F9.3, F9.4, F19.9 les définissent ; F20 les résout.
Partie C — Dépendances et propriété des outils
C.1 Règle de propriété
Une formule = une famille propriétaire
Chaque outil N1 vit dans une seule famille ; les autres l’appellent et ne le redéfinissent jamais.
Une divergence de définition entre familles est un défaut du catalogue, pas une variante.
C.2 Registre des attributions décidées
Notion
Propriétaire
Appelée par
Décidée au lot
Actualisation, facteurs d’actualisation
F1
F3, F5, F2 (modèles prévisionnels)
Lot F1-F5
Rendements et conversions de taux
F1
F4, F9, F19
Lot F1-F5
Pricing d’options (BSM, Garman-Kohlhagen, Black-76, Bachelier)
F1.7
F4.9, F5, F6.7, F7.4, F8.6, F19
Lot F1-F5
CAPM, SML
F9.3
F3, F4
Lot F1-F5
Régression, bêta
F10.6 / F11
F3, F4, F7, F8
Lot F1-F5
Merton
F5.7
F3.9, F19
Lot F1-F5
WACC
F3.1
F2 (ROIC vs WACC), F5
Lot F1-F5
Alpha de Jensen, tracking error, information ratio, Sharpe
F9.6
F4.1
Lot F6-F10
Estimateurs de volatilité OHLC
F4.1
F6, F7, F8
Lot F6-F10
Drawdown (métriques)
F19
F4, F9
Lot F6-F10
Test de Diebold-Mariano
F10.4
F11.10
Lot F11-F15
Clark-West, Giacomini-White, encompassing
F11.10
F12.6
Lot F11-F15
Condition de Marshall-Lerner
F13.2
F8.8, F18
Lot F11-F15
Dynamique de la dette publique
F17.6
F5.8, F18.8
Lot F11-F15
r*, NAIRU, output gap
F15.3 / F15.5 (moteur F11.7)
F5.3, F17, F3.2
Lot F11-F15
PPA (EKS, Geary-Khamis)
F14.9
F8.3
Lot F11-F15
Décomposition prix-volume-mix
F14.11
F2.12
Lot F11-F15
Utilité et aversion au risque (CRRA, CARA)
F13.3
F9
Lot F11-F15
Longstaff-Schwartz
F12.9
F7.4
Lot F11-F15
Valeur de Shapley
F13.6
F10.9 (SHAP), F14.11, F19.10, F20.8
Lot F11-F15
Analyse de survie
F13.11
F5.7, F13.10
Lot F11-F15
Filtre HP
F11.7
F15.3, F15.10
Lot F11-F15
CET1, LCR, NSFR, RWA, leverage ratio
F16.4
F2.10, F19.6, F17.9
Lot F16-F20
Règle de Taylor, shadow rate, probabilités de décision implicites
F17
F5.9, F15, F8
Lot F16-F20
VaR, ES, drawdown, contributions au risque de queue
F19
F4, F6, F9, F11.4
Lot F16-F20
Contributions à la variance
F9.1
F19.5
Lot F16-F20
Protocoles de validation
F4.6 / F12.13 / F19.4
À harmoniser
Lot F16-F20
Solveurs d’optimisation
F20
F9.3, F9.4, F19.9 (formulations)
Lot F16-F20
Solveurs de racines
F1.10
Toutes familles
Lot F16-F20
Entrées-sorties
F15.1
F18.6
Lot F16-F20
Stress tests
F12.11 (méthodo), F19.9 (agrégation), F16.6 (banques)
—
Lot F16-F20
Files d’attente
F12.12 (simulation), F20.9 (formules)
—
Lot F16-F20
Stablecoins
F6.6
F16.9
Lot F16-F20
C.3 Tableaux de dépendances d’origine
Dépendances F1-F5
Outil
Propriétaire
Utilisé par
Actualisation, facteurs d’actualisation
F1
F3, F5, F2 (modèles prévisionnels)
Rendements et conversions
F1
F4, F9, F19
CAPM, SML
F9
F3, F4
Régression, bêta
F10 / F11
F3, F4
Merton
F5
F3, F19
WACC
F3
F2 (ROIC vs WACC), F5
Pricing d’options
F1
F4, F5, F8, F19
Dépendances F6-F10
Outil
Propriétaire
Utilisé par
Copules, EVT
F10.2
F5, F19, F9.8
Registre de tests de préconditions
F10.4
Routage de toutes les familles
Corrections de tests multiples, DSR, PBO
F10.5
F4.6, F7.11, F8.5, F9.6
Régression, bêta
F10.6
F3, F4, F7, F8
CAPM, SML, Sharpe, alpha, TE, IR
F9
F3, F4, F6, F8
Black-Scholes, Garman-Kohlhagen, Black-76
F1.7
F4.9, F6.7, F7.4, F8.6
Volatilité OHLC
F4.1
F6, F7, F8
Courbe à terme et coût de portage
F7.2
F6.7 (base crypto), F8.2 (CIP)
Impact de marché
F4.7
F6.8, F8.9, F9.9
Monte Carlo
F12
F7.4, F9.5, F10.11
Dépendances F11-F15
Outil
Propriétaire
Utilisé par
Pipeline de qualification de série
F11.14
F4, F7, F8, F12, F15
GARCH, DCC, HAR
F11.4
F4.1, F9.2, F19
Cointégration, ECM
F11.6
F4.6, F7, F8
Kalman, HP
F11.7
F15.3, F15.5, F5.3
Régimes et ruptures
F11.8
F9.8, F15.3, F19
Prévision, métriques, baselines
F12
Toutes les familles
Monte Carlo, Longstaff-Schwartz
F12.9
F7.4, F9.5, F3.10
Élasticités, Marshall-Lerner
F13.2
F7.5, F8.8, F18, F15
Utilité, aversion au risque
F13.3
F9
Survie
F13.11
F5.7, F13.10
Formules d’indices, PPA
F14
F1.8, F2, F8.3, F15
Prix-volume-mix
F14.11
F2.12
Composites (FCI, diffusion)
F14.10
F15, F19
Output gap, r*, NAIRU
F15.3, F15.5
F5.3, F17, F3.2
Entrées-sorties
F15.1
F18
Dépendances F16-F20
Outil
Propriétaire
Utilisé par
CET1, LCR, NSFR, RWA, IRRBB
F16.4
F2.10, F19.6, F17.9
Impulsion de crédit, pass-through bancaire
F16.2
F17.4, F15.10
Règle de Taylor, shadow rate
F17.1
F5.9, F15, F8
Probabilités de décision implicites
F17.2
F5.9, F4.10
Dynamique de la dette, DSA
F17.6
F5.8, F18.8
Protection effective, gravité, PPML
F18.4, F18.5
F13, F15, F17
Commerce en valeur ajoutée, MRIO
F18.6
F15.1, F19.14
VaR, ES, drawdown, backtests
F19.2 à F19.4
F4, F6, F9, F11.4
Robustesse, tests de propriétés, codes d’erreur
F19.11 à F19.13
Toutes les familles
Solveurs et certificats
F20.1, F20.11
F9, F19.9, F5.3, F3.1
Files d’attente, EOQ, PERT
F20.9
F12.12, F2.4
C.4 Carte des dépendances par famille
Famille
Appelle (amont)
Appelée par (aval)
F1 — Mathématiques financières
Aucune (famille socle)
F2 (modèles prévisionnels), F3, F4, F5, F6.7, F7.4, F8.6, F9, F19
F2 — Comptabilité et analyse financière
F1 (actualisation), F14 (prix-volume-mix), F16.4 (ratios réglementaires bancaires), F10 (tests, Benford)
F3 (agrégats, FCFF), F5.8 (analyse émetteur), F12.8 (prévision entreprise), F13.10 (CAC/LTV)
F3 — Valorisation des entreprises
F1 (actualisation), F2 (agrégats), F9.3 (CAPM), F10.6 / F11 (bêta), F5 (coût de la dette, Merton), F12.9 (Monte Carlo), F15.11 (bornes de plausibilité), F19 (tornado)
F2 (ROIC vs WACC), F4 (valorisation de marché), F5.8, F19.11
F4 — Actions et marchés boursiers
F1.5 (rendements), F1.7 (options), F3 (multiples), F9.3 / F9.6 (CAPM, alpha, Sharpe), F10.5 (corrections de tests multiples), F10.6 (régression), F11.4 (GARCH, EWMA), F11.6 (cointégration), F19 (drawdown)
F6, F7, F8 (volatilité OHLC), F9 (liquidité), F19 (impact de marché)
F5 — Obligations et crédit
F1 (actualisation, interpolation), F2 (ratios), F10.2 (copules), F13.11 (survie), F15 / F17 (r*, dette publique), F20 (calibration)
F3 (coût de la dette, Merton), F9, F16.4 (IRRBB), F19 (crédit, Merton)
F6 — Cryptomonnaies et actifs numériques
F4.1 (vol OHLC), F4.7 (impact), F1.7 (options), F7.2 (portage), F10.2 (EVT), F19
F16.9 (stablecoins, CBDC)
F7 — Matières premières
F1.7 (options), F4.1 (vol OHLC), F4.6 (protocole de backtest), F5 (taux réels), F8 (devises), F11 (cointégration), F12.9 (Monte Carlo, LSM), F13.2 (élasticités), F18 (termes de l’échange)
F6.7 (base crypto), F8.2 (CIP), F19
F8 — Devises et Forex
F1.5 (rendements), F1.7 (options), F4.1, F4.6, F4.7, F7.2 (portage), F13.2, F14.9 (PPA), F15, F18
F17.8, F18.10, F19, F9 (couverture de portefeuille)
F9 — Portefeuille et allocation d’actifs
F1.5, F4.7, F10.2 / F10.8, F11.4 (DCC), F12.9 / F12.10, F13.3 (utilité), F19 (drawdown, CVaR), F20 (solveurs)
F3 (CAPM), F4, F6, F8, F19 (contributions)
F10 — Statistiques et probabilités
F11 (stationnarité), F20 (convexité, solveurs)
Toutes les familles (registre de préconditions) ; F3, F4, F7, F8 (régression, bêta) ; F5, F19, F9.8 (copules, EVT) ; F4.6, F7.11, F8.5, F9 (corrections de tests multiples)
F11 — Économétrie et séries temporelles
F10 (tests, bootstrap, HAC, régression)
F4.6, F7, F8, F9.2 (DCC), F12, F15 (output gap, r*, NAIRU), F5.3, F17, F19
F12 — Prévision et simulation
F10, F11, F13, F15
Toutes les familles (baselines, métriques) ; F3.10, F7.4, F9.5, F19, F20.7
F13 — Microéconomie quantitative
F1.2 (actualisation), F10.6 (IV, panel), F11.9 (DiD), F20.2 (DEA)
F7.5, F8.8, F18 (élasticités, Marshall-Lerner), F9 (utilité), F5.7 (survie), F10.9 (Shapley), F14.11 (Shapley), F15, F17
F14 — Indices de prix et de quantités
F1.8 (déflation), F10 (régression hédonique)
F1.8, F2.12, F8.3, F15, F17, F18.2
F15 — Macroéconomie quantitative
F11 (Kalman, HP, régimes), F12.8 (nowcasting), F14 (indices), F13
F3.2 (bornes de g), F5.3, F5.8, F16.2, F17, F18, F19.14
F16 — Monnaie et système bancaire
F5 (duration, taux, crédit), F11.6 (cointégration), F12.11 (scénarios), F15 (macro), F19 (stress), F6.6 (stablecoins)
F2.10, F17.4, F17.9, F19.6, F15.10
F17 — Politiques économiques et monétaires
F15.3 et F11.7 (r*, π*, output gap), F5.3 / F5.9 (ACM, OIS), F13.1 / F13.2, F15.6, F11.5, F11.9
F5.8, F18.8, F5.9, F15, F8
F18 — Commerce international
F8 (change), F13.2 (élasticités), F14.9 (termes de l’échange, PPA), F15.1 (entrées-sorties), F17.6 (forme de la dynamique de dette), F10.6 / F11.9 (PPML, DiD)
F8.8, F15, F17, F19.14
F19 — Risque et robustesse
F1.7 (grecs), F4.7 (liquidité), F5 (DV01, CS01, crédit), F10.2 (copules, EVT), F11.4 (GARCH), F12.9 (Monte Carlo), F12.11, F13.6 (Shapley), F16.4 (LCR, NSFR), F20 (reverse stress)
F4, F6, F9, F11.4 (VaR, ES, drawdown, backtests) ; toutes les familles (robustesse, tests de propriétés, codes d’erreur)
F20 — Optimisation et recherche opérationnelle
F9.3 / F9.4 (formulations), F19.9 (reverse stress), F5.3 (courbes), F10.8 (Higham), F12.9
F9, F19.9, F5.3, F5.4, F3.1, F2 (capex), F7.10, F13 / F17 (DEA, politique optimale)
C.5 Registre des propriétaires par famille
Famille
Outils et méthodes dont elle est propriétaire
F1 — Mathématiques financières
	•	Actualisation et facteurs d’actualisation
	•	Rendements et conversions de taux
	•	Bases de jours et calendriers
	•	Pricing d’options et dérivés élémentaires (BSM, Black-76, Bachelier, binomial, grecs, vol implicite)
	•	Solveurs de racines (Newton, Brent, bissection)
F2 — Comptabilité et analyse financière
	•	Agrégats (EBITDA, NOPAT, FCFF, BFR, dette nette)
	•	Ratios de rentabilité, liquidité, solvabilité
	•	Décomposition de Dupont
	•	Scores de défaillance et de qualité comptable
	•	Levier opérationnel et point mort
F3 — Valorisation des entreprises
	•	WACC
	•	DCF (FCFF, FCFE, APV), DDM
	•	Valeur terminale
	•	Multiples et comparables
	•	LBO
	•	Football field
F4 — Actions et marchés boursiers
	•	Estimateurs de volatilité OHLC (4.1)
	•	Impact de marché et microstructure (4.7)
	•	Signaux techniques (4.6)
	•	Études d’événements (4.10)
	•	Facteurs de style (4.5)
F5 — Obligations et crédit
	•	Pricing obligataire, duration, convexité
	•	Courbes des taux et modèles de taux
	•	Merton et modèles de défaut
	•	Spreads de crédit
	•	ECL IFRS 9 / CECL
F6 — Cryptomonnaies et actifs numériques
	•	Tokenomics (6.3)
	•	Valorisation on-chain (6.4)
	•	AMM, perte impermanente, health factor (6.6)
	•	Stablecoins (6.6)
F7 — Matières premières
	•	Courbe à terme et coût de portage (7.2)
	•	Contrat continu back-adjusted
	•	Ratio de couverture à variance minimale (7.10)
	•	Spreads énergétiques et agricoles
F8 — Devises et Forex
	•	Conventions FX et fixings
	•	CIP et basis
	•	Garman-Kohlhagen et surface de vol FX
	•	Ratios de couverture de change
F9 — Portefeuille et allocation d’actifs
	•	CAPM, SML, CML
	•	Sharpe, Treynor, alpha de Jensen, information ratio, tracking error (9.6)
	•	Contributions à la variance
	•	Formulations d’optimisation de portefeuille
	•	Attribution de performance
F10 — Statistiques et probabilités
	•	Registre des tests de préconditions (10.4)
	•	Copules et théorie des valeurs extrêmes (10.2)
	•	Corrections de tests multiples, Deflated Sharpe, PBO (10.5)
	•	Régression et bêta (10.6)
	•	Qualité des données et point-in-time (10.10)
F11 — Économétrie et séries temporelles
	•	Pipeline de qualification de série (11.14)
	•	GARCH, DCC, HAR, EWMA (11.4)
	•	Cointégration, ECM, ARDL (11.6)
	•	Kalman, filtre HP (11.7)
	•	Régimes et ruptures (11.8)
	•	Évaluation de modèles de séries (11.10)
F12 — Prévision et simulation
	•	Cadre de prévision, baselines, métriques (12.1, 12.6)
	•	Monte Carlo et Longstaff-Schwartz (12.9)
	•	Générateurs de scénarios économiques (12.10)
	•	Sensibilité globale (12.11)
	•	Options réelles et décision (12.12)
F13 — Microéconomie quantitative
	•	Élasticités et condition de Marshall-Lerner (13.2)
	•	Utilité et aversion au risque : CRRA, CARA (13.3)
	•	Valeur de Shapley (13.6)
	•	Analyse de survie (13.11)
	•	Analyse coût-bénéfice (13.8)
	•	HHI (marché)
F14 — Indices de prix et de quantités
	•	Formules d’indices (Laspeyres, Paasche, Fisher, Törnqvist, Lowe)
	•	Indices élémentaires (Jevons, Dutot, Carli)
	•	Chaînage et rebasage
	•	PPA (EKS, Geary-Khamis)
	•	Décomposition prix-volume-mix (14.11)
	•	Indices composites (14.10)
F15 — Macroéconomie quantitative
	•	Output gap, r*, NAIRU (15.3, 15.5)
	•	Entrées-sorties de Leontief (15.1)
	•	Comptabilité de la croissance (15.2)
	•	Loi d’Okun, courbe de Phillips (15.4, 15.5)
	•	Bibliothèque de bornes de plausibilité (15.11)
F16 — Monnaie et système bancaire
	•	CET1, LCR, NSFR, RWA, leverage ratio, MDA, IRRBB (16.4)
	•	Impulsion de crédit, pass-through bancaire (16.2)
	•	Agrégats monétaires et bilans de banques centrales (16.1)
	•	Z-score bancaire (16.4)
F17 — Politiques économiques et monétaires
	•	Règle de Taylor, shadow rate (17.1)
	•	Probabilités de décision implicites (17.2)
	•	Dynamique de la dette publique, DSA, solde primaire stabilisant (17.6)
	•	Évaluation de mesures budgétaires (17.7)
F18 — Commerce international
	•	Balance des paiements et NIIP (18.1)
	•	Modèles de gravité, PPML (18.4)
	•	Protection effective de Corden (18.5)
	•	Commerce en valeur ajoutée, MRIO (18.6)
	•	Incoterms, règles d’origine, coût rendu (18.9)
F19 — Risque et robustesse
	•	VaR, ES, drawdown, contributions au risque de queue (19.2–19.5)
	•	Backtesting des mesures de risque (19.4)
	•	Robustesse, score de fiabilité, confidence_status (19.11)
	•	Tests de vérification, golden tests (19.12)
	•	Codes de refus typés (19.13)
F20 — Optimisation et recherche opérationnelle
	•	Solveurs d’optimisation et certificats (20.1, 20.11)
	•	Files d’attente, EOQ, PERT (20.9)
	•	Programmation dynamique et contrôle optimal (20.6)
	•	Optimisation sous incertitude (20.7)
C.6 Outils les plus partagés et ordre d’implémentation
Rang
Outil
Famille
Utilisé par
Couche
1
Conventions de taux et de jours
F1.1
Toutes
Couche 1
2
Actualisation, VAN, TRI
F1.2
F2, F3, F5, F9, F20
Couche 1
3
Rendements et conversions
F1.5
F4, F6, F8, F9, F19
Couche 1
4
Statistique descriptive, tests, qualité des données
F10.1, F10.4, F10.10
Toutes (préconditions)
Couche 1
5
Régression, bêta
F10.6
F3, F4, F7, F8
Couche 1
6
Pipeline de qualification de série
F11.14
F4, F7, F8, F12, F15
Couche 1
7
Monte Carlo
F12.9
F3.10, F7.4, F9.5, F19
Couche 1
8
VaR, ES
F19.2
F4, F6, F9, F11.4
Couche 2
9
Solveurs avec certificats
F20.1, F20.11
F9, F19.9, F5.3, F3.1
Couche 1
10
Enveloppe, codes d’erreur, robustesse
F19.11 à F19.13
Toutes
Couche 0
C.7 Boucles et points d’attention du graphe
Boucle potentielle
Risque
Résolution
F3.1 WACC ↔ valeur de marché
Circularité valeur / structure de capital
Itération avec test de convergence, ou APV
F4.1 ↔ F11.4 ↔ F19.3 (volatilité)
Trois définitions d’EWMA et de volatilité
F11.4 propriétaire ; F4.1 garde l’OHLC ; F19.3 appelle
F11.7 → F15.3 / F15.5 → F17.1 → F5.3
r*, output gap et NAIRU circulent entre quatre familles
F11.7 fournit le moteur, F15 les définitions, F17 et F5 appellent : sens unique
F10.4 registre ↔ F11.2 / F11.8
Tests de séries déclarés en F11, registre en F10
Le registre référence les tests, il ne les duplique pas
F12.11 → F19.9 → F16.6
Trois niveaux de stress tests
Sens unique : méthodologie, agrégation, application bancaire
F9 ↔ F20
Formulation et résolution
F9 formule, F20 résout ; F20 ne dépend jamais de F9
F13.6 Shapley ← F10.9, F14.11, F19.10, F20.8
Dépendance en étoile
Acceptable : un seul propriétaire, quatre appelants
F19.11 robustesse ↔ toutes les familles
F19 appelle les autres pour comparer les méthodes, et toutes appellent F19 pour le statut
Séparer la bibliothèque de tests (N1) du moteur d’audit (N3)
Partie D — Catalogue des moteurs N3
Moteurs candidats par famille pilote. Chaque moteur combine plusieurs méthodes, expose les écarts et renvoie l’enveloppe commune.
N°
Moteur N3
Famille pilote
Contenu
Appelle
1
Diagnostic financier complet
F2
Rentabilité, liquidité, structure, qualité des résultats, risque de défaillance
F2.1–2.10, F3.1 (WACC), F5.6, F19.11
2
Qualité des résultats et détection de manipulation
F2
Accruals, Beneish, Piotroski, Benford (dépistage), retraitements
F2.1, F2.9, F10.12
3
Évaluation d’entreprise (moteur central)
F3
Sélectionne, selon le profil (cotée ou non, financière ou industrielle, flux positifs ou négatifs, cyclique ou non), un jeu de méthodes (DCF + multiples + patrimoniale ou Buffett) ; calcule les écarts ; signale les méthodes écartées et pourquoi ; rend une fourchette
F1, F2, F9.3, F10, F11, F12.9, F15.11, F19.11
4
Profil d’un titre
F4
Réunit valorisation, facteurs, risque, liquidité et signaux ; ne produit pas de recommandation
F3, F4.5, F4.7, F11.4, F19
5
Analyse de courbe et de risque de taux
F5
Construction de courbe, forwards, pentes, duration, convexité, scénarios de chocs
F1.6, F5.2, F5.3, F20.4
6
Analyse crédit d’un émetteur
F5
Ratios F2, spread de marché, PD structurelle et réduite, comparaison avec la notation
F2, F5.6, F5.7, F5.8
7
Risque d’un portefeuille obligataire
F5
Décomposition du rendement, DV01 / CS01, tracking error, attribution
F5.2, F5.10, F19
8
Profil d’un actif numérique
F6
Offre, valorisation, risque, liquidité
F6.1–6.5, F4.7, F19
9
Analyse d’une position DeFi
F6
Levier, liquidation, perte impermanente, risque de contrat
F6.6, F6.8, F19
10
Analyse d’un marché de matière première
F7
Courbe, fondamentaux, positionnement, valorisation par coût marginal
F7.2, F7.5, F7.11, F11, F13.2
11
Couverture d’une exposition physique
F7
Ratio de couverture, risque de base, liquidité des appels de marge, hedge accounting
F7.10, F8.7, F19.6
12
Analyse d’une paire
F8
Valeur d’équilibre, carry, positionnement, volatilité
F8.2–8.5, F13.2, F14.9
13
Risque de change d’un portefeuille ou d’une entreprise
F8
Exposition, couverture, coût
F8.7, F9, F18.10, F19
14
Construction de portefeuille
F9
Plusieurs optimiseurs, comparaison et sensibilité, écarts exposés
F9.2–9.4, F10.8, F11.4, F20
15
Analyse d’un portefeuille existant
F9
Risque, performance, attribution, diversification
F9.1, F9.6, F9.8, F19
16
Planification retraite ou objectif
F9
Monte Carlo, probabilité de succès
F9.5, F12.9, F12.10
17
Diagnostic statistique d’un jeu de données
F10
Qualité, distribution, outliers, tests ; renvoi vers F11 pour la stationnarité
F10.1, F10.4, F10.10, F11.2
18
Validation anti-surapprentissage d’un signal ou modèle
F10
CV purgée, corrections multiples, Deflated Sharpe, PBO
F10.5, F10.6, F9.6
19
Test guidé
F10
Choix automatique du bon test selon les données, avec justification
F10.4
20
Diagnostic d’une série temporelle
F11
Pipeline de qualification 11.14
F11.1–11.8, F10.4
21
Analyse de la relation entre deux séries
F11
Corrélation vs cointégration vs Granger, avec choix automatique OLS / ECM / ARDL / VAR
F11.2, F11.5, F11.6, F10.6
22
Détection de régimes et de ruptures
F11
Markov-switching, tests de rupture ; seules les probabilités filtrées en temps réel
F11.8
23
Prévision d’une série
F12
Qualification F11.14, plusieurs modèles + baseline + combinaison + intervalles + évaluation hors échantillon
F11.14, F12.1–12.7
24
Simulation de trajectoires de portefeuille ou d’objectif
F12
Bootstrap, Monte Carlo, probabilité de succès
F12.9, F12.10, F9.5
25
Analyse de sensibilité et d’incertitude d’un modèle
F12
Sobol, tornado, propagation d’incertitude
F12.11, F19.11
26
Nowcasting macro
F12
DFM, MIDAS, bridge avec ragged edge
F11.11, F12.8, F15.8
27
Analyse d’un marché
F13
Élasticités, structure, incidence d’un choc ou d’une taxe
F13.1, F13.2, F13.5
28
Analyse d’impact d’une fusion ou d’une politique de prix
F13
UPP, GUPPI, simulation de fusion, markup
F13.5, F13.10
29
Analyse coût-bénéfice
F13
VAN sociale, sensibilité au taux d’actualisation, externalités
F13.8, F1.2
30
Passage en termes réels et comparaisons
F14
Choix de l’indice, rebasage, raccordement, contrôles
F14.1–14.4, F14.12
31
Décomposition de l’inflation
F14
Contributions, mesures sous-jacentes, effets de base
F14.7
32
Décomposition prix-volume-mix d’une variation de CA ou de marge
F14
Effets prix, volume, mix, change, périmètre
F14.11, F2.12
33
Diagnostic macro d’un pays
F15
Cycle, inflation, travail, extérieur, dettes, probabilité de récession, sans prévision
F15.1–15.10, F17.6, F18
34
Analyse de l’inflation
F15
Décomposition F14.7, sous-jacente, offre vs demande, anticipations, pass-through, pression salariale, pente de Phillips
F14.7, F15.4, F15.5, F8.8
35
Scénario de choc et transmission
F15
VAR, multiplicateurs, DSGE, avec intervalles
F11.5, F15.6, F15.7
36
Datation et probabilité de récession
F15
Probit, Markov-switching, règle de Sahm
F15.3, F11.8, F12.8
37
Diagnostic d’une banque
F16
Solvabilité, liquidité, rentabilité, qualité des actifs, sensibilité aux taux, concentration du financement
F16.4, F16.5, F5.2, F2.10
38
Analyse monétaire et du crédit d’une zone
F16
Agrégats, impulsion de crédit, pass-through, conditions
F16.1–16.3, F11.6, F15.10
39
Stress test bancaire
F16
Scénario → satellites → pertes → NII → RWA → CET1
F16.6, F12.11, F5.7, F19.9
40
Suivi de la liquidité du système
F16
Heuristique de liquidité nette, corridor, repo
F16.1, F16.3, F5.9
41
Analyse de la politique monétaire d’une zone
F17
Règle de Taylor avec bandes, anticipations de marché, orientation, divergence entre règle, marché et consensus
F17.1, F17.2, F15.3, F5.9
42
Soutenabilité de la dette publique
F17
DSA déterministe et stochastique, chocs, espace budgétaire
F17.6, F11.5, F12.9
43
Évaluation d’une mesure budgétaire ou d’une réforme
F17
Coût net, multiplicateur selon régime, incidence, coût-bénéfice
F17.7, F15.6, F13.1, F13.8
44
Analyse d’un événement de banque centrale
F17
Surprise, réaction de marché, transmission estimée
F17.2, F17.4, F4.10
45
Diagnostic du commerce extérieur d’un pays
F18
Balance, termes de l’échange, parts de marché, structure, partenaires, gravité potentiel vs réel
F18.1, F18.2, F18.4, F18.7
46
Impact d’une mesure commerciale
F18
Droits, sanctions : équilibre partiel, incidence, détournement, sensibilité Armington
F18.5, F13.2, F11.9
47
Risque de chaîne d’approvisionnement
F18
Dépendances, concentration, propagation par entrées-sorties
F18.6, F15.1
48
Soutenabilité extérieure d’un pays
F18
NIIP, CA stabilisant, réserves, signaux
F18.8, F17.6, F8.8
49
Risque d’un portefeuille
F19
VaR / ES par plusieurs méthodes, backtest, stress, décomposition, liquidité, écarts entre méthodes exposés
F19.2–19.6, F12.9, F10.2
50
Stress test d’une exposition ou d’un portefeuille
F19
Scénarios historiques, hypothétiques, plausibilité
F19.9, F12.11, F20
51
Audit de robustesse d’un résultat AQE
F19
Sensibilité, stabilité, accord entre méthodes, statut de confiance
F19.11, F12.11, F11.8, F15.11
52
Validation d’un modèle de risque
F19
Backtest, diagnostic, comparaison
F19.4, F10.5, F11.10
53
Risque de contrepartie et de concentration
F19
EE, PFE, CVA, HHI nominatif, grands risques
F19.7, F5.7
54
Sélecteur et exécuteur d’optimisation
F20
Spécification → classification → solveur → résolution → certificat → contraintes actives et sensibilité
F20.1–20.11
55
Allocation de ressources et sélection de projets
F20
ILP sous budget
F20.5, F1.2, F20.9
56
Planification de l’exécution ou de la liquidation
F20
Almgren-Chriss sous contraintes de liquidité
F20.6, F4.7, F19.6
57
Calibration de modèle
F20
Multi-start, identifiabilité, régularisation, intervalles
F20.4, F5.4, F8.6
58
Diagnostic d’infaisabilité
F20
IIS, contraintes en conflit
F20.11
Partie E — Registre des hypothèses testables
Hypothèses dont le test alimente l’étape 3 du routage. Chaque hypothèse doit être associée, dans le registre de F10.4, à un test, un seuil, un code d’échec et une méthode alternative.
Famille
Hypothèses testables
F1 — Mathématiques financières
	•	cohérence des signes de flux
	•	unicité de la racine
	•	g < r
	•	périodicité cohérente entre taux et flux
	•	absence d’arbitrage (facteurs d’actualisation décroissants)
F2 — Comptabilité et analyse financière
	•	comparabilité des normes (IFRS vs US GAAP, FIFO vs LIFO)
	•	saisonnalité
	•	dénominateurs non nuls et positifs
	•	absence de croissance externe forte non retraitée
	•	unités et devise cohérentes
F3 — Valorisation des entreprises
	•	flux prévisibles
	•	structure de capital stable ou modélisée
	•	g < r
	•	comparables réellement comparables
	•	normes comptables homogènes
	•	cohérence nominal / réel et devise
F4 — Actions et marchés boursiers
	•	stationnarité des rendements
	•	hétéroscédasticité
	•	autocorrélation (momentum)
	•	liquidité suffisante
	•	absence de biais de survie
F5 — Obligations et crédit
	•	absence d’arbitrage sur la courbe
	•	convergence du solveur YTM
	•	stabilité des matrices de transition
	•	qualité des cotations (liquidité, bid / ask)
F6 — Cryptomonnaies et actifs numériques
	•	absence de wash trading dominant
	•	stationnarité locale
	•	historique suffisant (la plupart des tokens < 5 ans)
	•	cohérence entre sources de données
F7 — Matières premières
	•	stationnarité des spreads (cointégration, F11)
	•	saisonnalité
	•	stockabilité
	•	liquidité des maturités éloignées
F8 — Devises et Forex
	•	convertibilité
	•	stabilité des relations macro
	•	régime de change en vigueur
	•	liquidité de la paire
	•	cohérence des fuseaux horaires
F9 — Portefeuille et allocation d’actifs
	•	stabilité de la covariance (test sur sous-périodes)
	•	N/T
	•	normalité ou queues
	•	absence de rendements lissés
	•	liquidité suffisante pour appliquer l’allocation
F10 — Statistiques et probabilités
	•	indépendance
	•	normalité
	•	homoscédasticité
	•	taille d’échantillon
	•	absence de biais de sélection (F10 est le lieu où ces tests sont définis une seule fois)
F11 — Économétrie et séries temporelles
	•	stationnarité
	•	absence de ruptures
	•	résidus blancs
	•	stabilité des paramètres
	•	exogénéité
	•	absence de variables omises non stationnaires
F12 — Prévision et simulation
	•	stabilité du processus générateur
	•	représentativité de l’historique
	•	absence de fuite
	•	calibration des intervalles
F13 — Microéconomie quantitative
	•	identification (instruments valides et forts)
	•	exogénéité
	•	agrégation
	•	stabilité des préférences
	•	définition du marché
F14 — Indices de prix et de quantités
	•	substitution (corrélation prix-quantité)
	•	stabilité des poids
	•	homogénéité de qualité
	•	disponibilité des quantités
	•	données manquantes
F15 — Macroéconomie quantitative
	•	stabilité des paramètres (Phillips, Okun)
	•	qualité et révisions des données
	•	mesure du potentiel
	•	régime (borne zéro, ouverture)
	•	identification des chocs
F16 — Monnaie et système bancaire
	•	stabilité de la demande de monnaie
	•	régime de réserves (rares ou abondantes)
	•	cohérence des définitions entre juridictions
	•	qualité des données de bilan (périmètre, consolidation)
	•	stabilité des betas de dépôts
F17 — Politiques économiques et monétaires
	•	stabilité des coefficients de réaction
	•	validité de r* et des écarts de production
	•	déterminacy
	•	exogénéité (la politique répond à l’économie, d’où identification)
	•	régime en vigueur (borne zéro, change fixe)
	•	qualité des données temps réel
F18 — Commerce international
	•	endogénéité des politiques commerciales
	•	stabilité des élasticités
	•	qualité des données miroirs
	•	absence de réexportation
	•	représentativité des valeurs unitaires
	•	décalages temporels (courbe en J)
F19 — Risque et robustesse
	•	stationnarité locale des P&L
	•	indépendance des exceptions
	•	nombre d’observations en queue
	•	représentativité des scénarios
	•	stabilité de la dépendance
	•	convergence numérique
F20 — Optimisation et recherche opérationnelle
	•	convexité (PSD de la matrice, règles DCP)
	•	faisabilité
	•	qualification des contraintes
	•	unicité de l’optimum
	•	échelle des variables
	•	stabilité de la solution aux petites perturbations
Partie F — Registre transversal des pièges et erreurs potentielles
Cette partie regroupe les pièges qui traversent plusieurs familles (95 entrées), classés par type. Les pièges propres à une famille figurent dans le chapitre de la famille.
F.1 Données et temps
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
T-01
Critique
Look-ahead bias
Utiliser à la date t une information non disponible à t : données révisées, statistiques sur l’échantillon entier, désaisonnalisation complète, winsorisation globale
Point-in-time, vintages, fenêtres causales ; test de décalage temporel
F4, F10, F11, F15
T-02
Critique
Survivorship bias
Univers actuel appliqué au passé : les sociétés radiées disparaissent
Univers historique incluant les radiés, délistés, fusionnés
F4, F9, F10
T-03
Critique
Données révisées vs temps réel
PIB, emploi, inflation sont révisés ; le modèle « aurait su »
Bases de vintages ; évaluation en temps réel
F11, F12, F15
T-04
Élevée
Date de publication ≠ date de référence
COT, short interest, comptes, statistiques macro publiés avec décalage
Calendrier de publication ; indexer sur la date de disponibilité
F4, F7, F15
T-05
Élevée
Opérations sur titres mal traitées
Splits, dividendes, spin-offs, rachats : prix non ajustés
Prix ajustés ; contrôle contre les corporate actions
F4
T-06
Élevée
Restatements comptables
Comptes retraités rétroactivement
Vintage des comptes ; flag restatement
F2
T-07
Élevée
Unités et échelle
Milliers vs millions, bps vs %, pips, devise
Contrôle d’unité à l’entrée ; unités dans l’enveloppe
F2, F14, F18
T-08
Élevée
Devises non converties ou converties à la mauvaise date
Taux de change de clôture vs moyen vs transactionnel
Source et horodatage de tout taux
F2, F8
T-09
Critique
Valeur manquante traitée comme zéro ou comblée en silence
Distorsion invisible
NA explicite ; traitement journalisé dans checks
F10
T-10
Élevée
Fuseaux horaires, jours fériés, clôtures non synchrones
Prix à des instants différents ; calendriers hétérogènes
Calendriers versionnés ; horodatage UTC
F4, F6, F8
T-11
Moyenne
Fréquences non alignées
Mensuel vs trimestriel ; ragged edge
Alignement explicite ; MIDAS
F11
T-12
Élevée
Choix de la période d’étude après coup
Fenêtre sélectionnée parce qu’elle confirme
Plusieurs fenêtres ; robustesse aux sous-périodes
Toutes
T-13
Élevée
Sources multiples non réconciliées
Écarts de prix, de volumes, de définitions
Réconciliation et règle de priorité
F6, F18
T-14
Moyenne
Ruptures méthodologiques de série
Changement de base, de définition, de périmètre
Détection de rupture ; raccordement documenté
F14, F15, F16
F.2 Conventions et définitions
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
C-01
Élevée
Annualisation incohérente
252 vs 365 vs 260 ; √T appliqué hors i.i.d.
Fréquence d’annualisation dans l’entrée ; défaut par classe d’actifs
F4, F6, F9, F19
C-02
Élevée
Rendement arithmétique, géométrique, log mélangés
Non additifs ; volatility drag
Convention explicite ; conversion
F1, F9
C-03
Élevée
Taux nominal, effectif, continu confondus
Composition omise
Conversion explicite ; périodicité
F1, F5
C-04
Élevée
Base de jours, fin de mois, années bissextiles
Act/360 vs Act/365 : environ 1,4 % d’écart
Base obligatoire ; golden tests
F1, F5
C-05
Élevée
Nominal vs réel ; devise
Flux réels actualisés en nominal
Contrôle de cohérence
F3, F15, F17
C-06
Élevée
Timing des flux
t=0 vs t=1 ; début / fin de période ; milieu d’année
Convention paramétrée
F1, F3, F13
C-07
Élevée
Convention de signe
BPM6, dette nette, flux de trésorerie
Convention unique documentée
F2, F18
C-08
Moyenne
Arrondis
Intermédiaires vs finaux ; règles légales
Arithmétique décimale ; arrondi final
F1.4, F14.11
C-09
Élevée
Définitions concurrentes
EBITDA, dette nette, ARR, M3, déflateur, churn
Définition dans la fiche et dans l’entrée
F2, F14, F16
C-10
Élevée
Écart-type d’échantillon vs population
n vs n−1
Convention figée
F10
C-11
Moyenne
Exercice fiscal vs calendaire ; LTM vs NTM
Décalage temporel
Calendarisation
F3
C-12
Élevée
Moyenne vs fin de période
Ratios sous- ou sur-estimés
Convention paramétrée
F2
F.3 Statistique et économétrie
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
S-01
Critique
Régression fallacieuse
Séries non stationnaires : R² élevé sans relation
Tests de racine unitaire, cointégration
F10, F11
S-02
Critique
Comparaisons multiples, p-hacking, data snooping
Essais multiples de paramètres ou signaux
Holm, BH, DSR, PBO, White RC
F4, F7, F8, F9, F10
S-03
Critique
Surapprentissage
Sélection du modèle sur l’échantillon de test
Walk-forward, CV purgée, échantillon réservé
F4, F9, F10, F12
S-04
Critique
Fuite de données (leakage)
Features futures, normalisation globale, CV aléatoire
Pipeline causal ; purge et embargo
F10, F12
S-05
Élevée
Corrélation ≠ causalité
Variables omises, causalité inverse, endogénéité
Identification explicite ; étiqueter prédictif vs structurel
F10, F11, F13, F17
S-06
Élevée
Instruments faibles
Estimateur 2SLS biaisé, inférence invalide
Stock-Yogo, Anderson-Rubin
F10, F13
S-07
Élevée
Erreurs-types invalides
Autocorrélation, hétéroscédasticité, clusters
HAC, cluster-robust
F10, F11
S-08
Élevée
Observations chevauchantes
Autocorrélation induite par la construction
Hodrick, Newey-West
F11
S-09
Élevée
Biais de Stambaugh
Régresseur prédictif persistant
IVX, correction
F11
S-10
Élevée
Extrapolation hors domaine
Valeurs hors de la plage d’estimation
OUT_OF_DOMAIN ; bornes de plausibilité
Toutes
S-11
Élevée
Petits échantillons et faible puissance
VaR 99 % sur 250 jours, tests sur quelques observations
INSUFFICIENT_DATA ; intervalles ; puissance rapportée
F10, F19
S-12
Critique
Hypothèse i.i.d. sur séries dépendantes
Bootstrap simple, erreurs-types naïves
Block bootstrap ; HAC
F10, F12
S-13
Élevée
Normalité supposée
Queues épaisses sous-estimées
Student, EVT, mélanges
F6, F9, F19
S-14
Élevée
Instabilité des paramètres et des régimes
Relations qui se brisent
Tests de rupture ; fenêtres glissantes
F11, F15, F17
S-15
Élevée
P-value sans taille d’effet
Significatif ≠ important
Taille d’effet, intervalle, puissance
F10
S-16
Élevée
Biais de publication, déclin post-publication
Anomalies publiées disparaissent
Seuil t > 3 ; test hors échantillon récent
F4, F7, F8
S-17
Moyenne
Agrégation trompeuse
Paradoxe de Simpson
Analyse par sous-groupes
F10, F13
S-18
Élevée
R² et comparaisons de modèles inégaux
Constante, transformations différentes
Métriques hors échantillon
F10, F12
S-19
Moyenne
Régression à la moyenne confondue avec un effet
Sélection sur valeurs extrêmes
Groupe de contrôle
F10, F13
S-20
Moyenne
Moyenne d’ensemble vs trajectoire (non-ergodicité)
Rendement attendu ≠ rendement typique
Rendement géométrique ; simulation de trajectoires
F1, F9
F.4 Modèles financiers et économiques
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
M-01
Critique
Valeur terminale dominante
L’hypothèse terminale détermine la valeur
Part de la VT affichée ; sensibilité WACC × g
F3
M-02
Critique
Taux de croissance ≥ taux d’actualisation
Valeur infinie ou négative
Refus ; bornes F15.11
F1, F3
M-03
Élevée
Circularité valeur / structure de capital
WACC dépend de la valeur
Itération ou APV
F3
M-04
Élevée
Comparables non comparables
Normes, capital intensity, cycle
Normalisation ; dispersion
F3
M-05
Élevée
Multiples à dénominateur négatif ou nul
Ratio sans signification
Refus ; autre multiple
F3
M-06
Élevée
Black-Scholes hors domaine
Barrières, américaines, taux négatifs, vol plate
Modèle adapté
F1, F4, F8
M-07
Élevée
Probabilité risque-neutre (Q) lue comme probabilité réelle (P)
Prime de risque incluse dans les prix
Étiqueter ; ratio λ
F5, F17
M-08
Critique
VaR non sous-additive, VaR gaussienne
Sous-estime la queue ; additivité fausse
ES principale ; EVT
F19
M-09
Élevée
Optimisation sur intrants bruités
L’optimiseur maximise l’erreur d’estimation
Shrinkage, BL, 1/N de comparaison
F9
M-10
Élevée
Corrélations de crise ≠ corrélations moyennes
La diversification disparaît en stress
Corrélations de stress, dépendance de queue
F9, F19
M-11
Élevée
Duration modifiée pour options intégrées
Flux dépendants des taux
Duration effective, OAS
F5
M-12
Élevée
Copule gaussienne
Pas de dépendance de queue
Alternatives ; sensibilité
F5, F19
M-13
Élevée
Stratégies à gains petits et pertes rares
Carry, vente de volatilité : asymétrie négative
Mesures de queue ; stress
F7, F8, F9
M-14
Élevée
Backtests sans coûts ni impact
Alpha brut illusoire
Coûts de F4.7 obligatoires
F4, F7, F8, F9
M-15
Élevée
Modèle calibré sur un régime appliqué à un autre
Taux bas vs taux hauts, pré / post 2008
Test de rupture ; stress de régime
F11, F16, F17
M-16
Moyenne
Critique de Lucas / loi de Goodhart
La relation estimée change quand la politique change
Scénarios conditionnels ; humilité
F15, F17
F.5 Numérique et implémentation
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
N-01
Élevée
Flottant binaire pour des montants
Arrondis cumulés
Décimal pour la monnaie
F1, F19
N-02
Élevée
Non-convergence, racines multiples, dépendance à l’initialisation
Solveurs de racines
NON_CONVERGENCE ; Brent borné
F1, F5, F20
N-03
Élevée
Mal-conditionnement des matrices
Inversion directe de matrices quasi singulières
Nombre de conditionnement ; Cholesky, SVD, shrinkage
F9, F10, F20
N-04
Élevée
Monte Carlo : nombre de chemins, graine, variance
Erreur de simulation non maîtrisée
Erreur standard ; n calculé ; graine
F12, F19
N-05
Élevée
Discrétisation instable
Euler sur processus à variance
Schémas adaptés (QE, exact)
F12
N-06
Élevée
Dénominateurs nuls, NaN, ∞
Propagation silencieuse
Codes typés ; contrôles d’entrée
Toutes
N-07
Élevée
Optimum local, tolérances, threads non déterministes
Solutions non reproductibles
Multi-start ; graine ; version du solveur
F20
N-08
Moyenne
Débordements et sous-dépassements
exp, log, produits de petites probabilités
Calcul en log ; garde-fous
F10, F12
N-09
Élevée
Interpolation ou extrapolation hors bornes
Courbes de taux, surfaces de vol
Interdiction ou alerte
F1, F5, F8
N-10
Moyenne
Versions de bibliothèques différentes
Résultats différents
Tests de non-régression ; versions figées
Toutes
N-11
Moyenne
Arrêt anticipé silencieux (limite de temps)
Solution partielle prise pour optimale
Statut explicite
F20
N-12
Élevée
Cache ou état partagé
Résultats d’une version antérieure réutilisés
Clé de cache incluant version et entrées
Toutes
F.6 Agents, LLM et gouvernance
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
A-01
Critique
Chiffre cité hors enveloppe
Hallucination numérique
Règle d’or : aucun chiffre hors enveloppe
Toutes
A-02
Critique
Constantes réglementaires restituées de mémoire
Seuils, dates, taux périmés
Registre de constantes daté et sourcé
F13, F16, F18, F19
A-03
Élevée
Résumé qui supprime warnings et limites
Perte d’information critique
Warnings repris obligatoirement
Toutes
A-04
Élevée
Surconfiance
Résultat présenté sans confidence_status
Statut de confiance obligatoire
Toutes
A-05
Élevée
Choix de méthode par le LLM
Non reproductible et non audité
Routage déterministe
Toutes
A-06
Élevée
Interprétation causale d’un résultat corrélationnel
Granger, régression, corrélation
Étiquette prédictif vs structurel
F10, F11
A-07
Élevée
Confusion prévision / scénario / stress
Probabilité implicite non voulue
Étiquette de type de sortie
F12, F16, F19
A-08
Élevée
Recommandation d’investissement déguisée
Résultats présentés comme conseil
Résultats seulement ; pas de recommandation
F3, F4, F9
A-09
Élevée
Sources mélangées sans traçabilité
Impossible de reproduire
inputs_used complet
Toutes
A-10
Élevée
Perte d’unités lors de la restitution
Millions vs milliards
Unités dans result
Toutes
A-11
Moyenne
Résultats non déterministes
Même question, valeurs différentes
Graine ; version ; cache
Toutes
A-12
Élevée
Données externes prises pour des instructions
Injection de consignes via pages web ou fichiers
Données traitées comme données
Toutes
A-13
Moyenne
Mélange entre heuristique et valorisation
Indicateur de régime présenté comme valeur
Étiquetage obligatoire
F3, F6, F15
F.7 Réglementaire et juridiction
Réf
Gr.
Piège
Mécanisme
Parade AQE
Familles
R-01
Critique
Formules et seuils codés en dur
Changent selon texte, juridiction, version
Paramétrage versionné
F13, F16, F18, F19
R-02
Élevée
Dates d’entrée en vigueur et phasing
Bâle III, FRTB, MiCA, GENIUS Act : calendriers mouvants
Date d’effet dans le paramètre ; revérification
F6, F16, F19
R-03
Élevée
Définitions par juridiction
M3, dette Maastricht vs SEC, IPC vs IPCH
Définition par zone
F14, F15, F16, F17
R-04
Élevée
Fiscalité codée en dur
Plus-values crypto, tax-loss harvesting
Module paramétré par juridiction
F6, F9
R-05
Élevée
Indices contractuels recalculés
Provisoire vs définitif, arrondis
Indice officiel publié
F14
R-06
Élevée
Notations confidentielles traitées comme calculables
CAMELS
Proxys publics
F16
R-07
Moyenne
Licences et conditions d’usage des données
Fournisseurs de données
Registre des sources
Toutes
R-08
Élevée
Versions de nomenclatures
Incoterms, SH, IFRS
Version dans l’entrée
F2, F18
F.8 Index des pièges critiques par famille
Pièges de gravité critique issus des chapitres de famille : ceux qui imposent un refus ou une alerte bloquante.
Réf
Famille
Piège critique
Parade AQE
F1-P01
F1
TRI sur flux non conventionnels
Compter les changements de signe ; basculer sur VAN ou MIRR ; refuser le TRI si non unique
F1-P04
F1
Fonction VAN de type tableur appliquée à un flux initial en t=0
Convention t=0 / t=1 explicite dans l’entrée ; test de référence
F1-P09
F1
Gordon avec g ≥ r
Refus OUT_OF_DOMAIN ; g ≤ borne de croissance nominale potentielle (F15.11)
F1-P13
F1
Moyenne arithmétique pour projeter un rendement composé
Géométrique pour la richesse ; arithmétique pour l’espérance sur une période
F1-P21
F1
Black-Scholes sur options américaines avec dividendes discrets importants
Binomial ou PDE ; alerte au-delà d’un seuil de dividende
F2-P01
F2
Altman original appliqué à une banque, une assurance ou une société de services
Choisir Z / Z′ / Z″ selon le profil ; refuser hors échantillon ; étiqueter « indice, non preuve »
F2-P06
F2
Ignorer IFRS 16 dans dette nette / EBITDA
Version pre/post IFRS 16 explicite ; EBITDAR pour comparer
F2-P10
F2
Ratios à dénominateur nul ou négatif (ROE avec fonds propres négatifs)
OUT_OF_DOMAIN ou ratio « non significatif »
F3-P01
F3
DCF/FCFF pour une banque ou une assurance
DDM ou excess return (3.7)
F3-P02
F3
Valeur terminale avec g ≥ WACC ou g > croissance nominale potentielle
Refuser ; g ≤ borne F15.11
F3-P03
F3
Valeur terminale > 75-80 % de l’EV sans alerte
Warning obligatoire ; afficher part de la VT et multiples implicites
F3-P13
F3
P/E avec bénéfices négatifs ou proches de zéro
Refuser ; EV/Sales, EV/EBITDA ou DCF
F4-P01
F4
Prix non ajustés des splits et dividendes
Prix ajustés ; contrôle contre les opérations sur titres
F4-P06
F4
Facteurs publiés pris pour acquis
Tests de stabilité, coûts, Deflated Sharpe, seuil t > 3 (F10.5)
F4-P09
F4
Backtest sans contrôle du look-ahead et du survivorship bias
Données point-in-time ; univers historique incluant les radiés
F4-P10
F4
Essai de nombreux indicateurs ou paramètres sans correction
White RC, SPA, Deflated Sharpe, PBO (F10.5)
F5-P09
F5
Courbe aux facteurs d’actualisation non décroissants ou forwards négatifs injustifiés
Contrôles obligatoires ; repricing des instruments d’entrée
F5-P18
F5
Copule gaussienne sans test de dépendance de queue
Copules alternatives ; sensibilité (F10.2)
F6-P01
F6
Prix d’une seule venue peu liquide ; volumes déclarés sans filtrage
Agrégation multi-venues, VWAP, filtrage
F6-P09
F6
Stock-to-Flow utilisé pour une prévision chiffrée
Heuristique ; interdit en prévision
F6-P12
F6
P/E ou DCF classique sans flux attribués au token
Exiger fee switch, rachats ou distribution réels
F6-P18
F6
Health factor sans scénario de gap d’oracle ni cascade
Simulation de cascade ; marges
F7-P01
F7
Contrat continu non ajusté pour un backtest
Back-adjusted ou ratio-adjusted
F7-P16
F7
Stack-and-roll sans plan de liquidité (cas Metallgesellschaft)
Plan de liquidité ; programme en couches
F8-P05
F8
UIP utilisée comme prévision
Interdite comme prévision
F9-P01
F9
Moyenne historique des rendements comme intrant brut d’optimisation
Black-Litterman, équilibre, shrinkage, optimisation robuste
F9-P02
F9
Covariance d’échantillon quand N est proche de T
Shrinkage, RMT ; contrôle du ratio N/T
F10-P04
F10
Z-scores ou statistiques roulantes calculés sur l’échantillon entier
Fenêtres expansives ou roulantes causales
F10-P09
F10
Bootstrap i.i.d. sur séries dépendantes
Block ou stationary bootstrap
F10-P16
F10
Aucune correction des comparaisons multiples
Holm, BH, Deflated Sharpe
F10-P19
F10
OLS sur séries non stationnaires
Tests F11.2 ; cointégration ou différences
F10-P20
F10
Corrélation interprétée comme causalité
Stratégie d’identification explicite
F10-P30
F10
Fuite de données (features futures, normalisation globale)
Pipeline causal
F10-P32
F10
Comblement silencieux des valeurs manquantes
Journal ; refuser ou dégrader explicitement
F10-P34
F10
Données révisées pour simuler le passé
Point-in-time, vintages
F11-P01
F11
Série révisée utilisée pour évaluer ce qu’un modèle aurait prévu
Vintages, données en temps réel
F11-P17
F11
Régression en niveaux sans test de cointégration
Tests F11.2 puis F11.6
F11-P24
F11
Probabilités lissées de Markov-switching en temps réel
Probabilités filtrées seulement
F12-P01
F12
Prévision sans baseline ni mesure d’incertitude
Baseline et intervalle obligatoires
F12-P17
F12
Monte Carlo quand une formule fermée exacte existe
Formule fermée
F12-P22
F12
Mélange d’ESG risk-neutral et real-world dans un même calcul
Séparation stricte
F13-P01
F13
OLS prix-quantité sur points d’équilibre
Arbre de sélection ; instrument ou variation exogène ; sinon « non identifié »
F13-P12
F13
HHI sans définition du marché pertinent
Test du monopoleur hypothétique
F14-P05
F14
Contributions à la croissance par simple soustraction de volumes chaînés
Formule spécifique de contribution
F14-P19
F14
Indexation contractuelle avec valeur recalculée plutôt que publiée
Indice officiel publié ; juridiction paramétrée
F15-P05
F15
Output gap ponctuel comme intrant précis
Bande d’incertitude obligatoire
F15-P21
F15
Test de bulle utilisé comme signal de timing
Étiqueter indicateur, pas timing
F16-P09
F16
Formules réglementaires codées en dur
Paramétrage par texte / juridiction / version
F16-P12
F16
Fonds propres comptables pris pour fonds propres économiques
Mark-to-market HTM ; dépôts non assurés ; concentration du financement
F16-P16
F16
Modèle comportemental calibré sur cycle de taux bas appliqué à une remontée rapide
Stress de remontée ; recalibrage
F17-P01
F17
Règle de Taylor comme prédiction de la décision
Comparaison règle / marché / consensus ; bandes
F17-P11
F17
Taux de marché sans risque dans la dynamique de la dette
Taux implicite = intérêts / dette(t−1)
F18-P07
F18
OLS log-linéaire en supprimant les zéros
PPML
F19-P02
F19
VaR agrégée par addition
ES principale ; VaR jamais additionnée
F19-P17
F19
Copule gaussienne sans test de dépendance de queue
Sensibilité à la dépendance
F19-P25
F19
Résultat livré sans robustesse ni confidence_status
Champs obligatoires dans l’enveloppe
F19-P28
F19
Repli silencieux en cas d’échec
Échec explicite ; codes typés
F20-P03
F20
QP sur matrice non PSD sans correction
Higham ; projection PSD
F20-P20
F20
Problème infaisable renvoyant un résultat dégradé sans le dire
Renvoyer l’IIS (contraintes en conflit)
Partie G — Registre des constantes, seuils et paramètres
Statut des valeurs
Vérifié en ligne : confronté à des sources publiques le 26 octobre 2026 ; à revérifier avant tout usage réglementaire.
Littérature ou texte de référence : valeur usuelle, à confirmer à la source primaire au moment de la fiche.
À sourcer : valeur non figée ; ne jamais coder en dur.
Convention AQE à décider : choix de conception à arbitrer.

Paramètre
Valeur de référence
Famille
Statut
Note
Seuils HHI (fusions, États-Unis)
Présomption si HHI post-fusion > 1 800 et variation > 100, ou part combinée > 30 % et variation > 100. Anciens seuils de 2010 : 2 500 et variation > 200
F13.5
Vérifié en ligne (26/10/2026)
Lignes directrices DOJ / FTC du 18 décembre 2023. Statut juridique à revérifier à chaque usage ; autres juridictions à sourcer.
Basel III dans l’UE
La plupart des exigences sont en vigueur depuis le 1er janvier 2025 (CRR3 / CRD6) ; output floor phasé (transition jusqu’en 2030)
F16.4, F19
Vérifié en ligne (26/10/2026)
Output floor de Bâle : 72,5 %. Phasing exact à confirmer au texte.
FRTB (risque de marché) dans l’UE
Application reportée au 1er janvier 2027 ; mesures de relief temporaires (jusqu’à trois ans) adoptées par acte délégué le 4 juin 2026, sous contrôle du Parlement et du Conseil
F16.4, F19.3
Vérifié en ligne (26/10/2026)
Suivre le contrôle parlementaire ; l’EBA doit remettre un rapport en juillet 2026.
Basel 3.1 au Royaume-Uni
Mise en œuvre au 1er janvier 2027 ; FRTB-IMA proposé pour le 1er janvier 2028 dans une consultation de la PRA
F16.4
Vérifié en ligne (26/10/2026)
Statut final de la proposition à revérifier.
Basel III aux États-Unis
Calendrier incertain ; la Commission européenne note que le Royaume-Uni et les États-Unis devraient retarder l’application complète du FRTB au-delà de 2027
F16.4
Vérifié en ligne (26/10/2026)
Traiter comme paramètre juridictionnel daté.
Ratios minimaux de Bâle III
CET1 4,5 % ; Tier 1 6 % ; capital total 8 % ; coussin de conservation 2,5 % ; leverage ratio 3 % ; LCR ≥ 100 % ; NSFR ≥ 100 %
F16.4
Littérature ou texte de référence, à confirmer à la source primaire
Exigences effectives par banque (pilier 2, coussins) à paramétrer.
Traffic light de Bâle (VaR 99 %, 250 jours)
Zone verte 0 à 4 exceptions ; jaune 5 à 9 ; rouge 10 et plus. Majoration du multiplicateur en zone jaune de 0,40 (5) à 0,85 (9), 1,00 en zone rouge
F19.4
Littérature ou texte de référence, à confirmer à la source primaire
Source BCBS (1996) ; version en vigueur à sourcer.
Kupiec LR_uc
Seuils χ²(1) : 3,841 (5 %), 6,635 (1 %)
F19.4
Littérature ou texte de référence, à confirmer à la source primaire
—
Altman Z original
Z = 1,2·X1 + 1,4·X2 + 3,3·X3 + 0,6·X4 + 1,0·X5 ; zones : > 2,99 sûre, 1,81 à 2,99 grise, < 1,81 détresse
F2.9
Littérature ou texte de référence, à confirmer à la source primaire
Manufacturières cotées américaines.
Altman Z′ (non coté)
0,717·X1 + 0,847·X2 + 3,107·X3 + 0,420·X4 + 0,998·X5 ; seuils 2,9 et 1,23
F2.9
Littérature ou texte de référence, à confirmer à la source primaire
—
Altman Z″ (non-manufacturier, émergents)
3,25 + 6,56·X1 + 3,26·X2 + 6,72·X3 + 1,05·X4 ; seuils 2,6 et 1,1
F2.9
Littérature ou texte de référence, à confirmer à la source primaire
—
Beneish M-score
Seuil de −1,78 pour le modèle à 8 variables
F2.9
Littérature ou texte de référence, à confirmer à la source primaire
Dépistage, pas preuve.
Piotroski F-score
Score de 0 à 9
F2.9
Littérature ou texte de référence, à confirmer à la source primaire
—
Règle de Sahm
Moyenne mobile 3 mois du taux de chômage au moins 0,5 point au-dessus de son minimum des 12 mois précédents
F15.3
Littérature ou texte de référence, à confirmer à la source primaire
Signal rétrospectif de déclenchement.
Filtre HP : λ
1 600 trimestriel ; 6,25 annuel ; 129 600 mensuel (Ravn-Uhlig)
F11.7
Littérature ou texte de référence, à confirmer à la source primaire
—
Écart crédit/PIB (Bâle)
HP unilatéral avec λ = 400 000
F15.10
Littérature ou texte de référence, à confirmer à la source primaire
—
Facteurs : seuil de significativité
t > 3,0 pour de nouveaux facteurs (Harvey-Liu-Zhu)
F10.5
Littérature ou texte de référence, à confirmer à la source primaire
—
Instruments : force
Règle usuelle F > 10 (Stock-Yogo) ; insuffisante pour l’inférence, utiliser des tests robustes à instruments faibles
F10.6, F13.2
Littérature ou texte de référence, à confirmer à la source primaire
Ne pas utiliser F > 10 comme unique critère.
Newey-West : troncature
Règle usuelle floor(4·(T/100)^(2/9))
F10.3
Littérature ou texte de référence, à confirmer à la source primaire
Alternatives automatiques à documenter.
AHP : cohérence
Ratio de cohérence CR < 0,1
F20.8
Littérature ou texte de référence, à confirmer à la source primaire
—
DEA : taille d’échantillon
n ≥ max{m·s, 3·(m + s)}
F13.4
Littérature ou texte de référence, à confirmer à la source primaire
m entrées, s sorties.
GARCH : taille d’échantillon minimale
De l’ordre de 500 observations
F11.4
À sourcer
Seuil indicatif.
Part de la valeur terminale (alerte)
75 à 80 % de l’EV
F3.2
Convention AQE à décider
Seuil d’alerte à fixer.
Bitcoin : halving
Tous les 210 000 blocs (environ quatre ans)
F6.3
Littérature ou texte de référence, à confirmer à la source primaire
Prochaines dates à sourcer.
MiCA
Dispositions stablecoins applicables depuis le 30 juin 2024 ; ensemble du règlement depuis le 30 décembre 2024 ; transition des prestataires de services crypto au plus tard jusqu’au 1er juillet 2026
F6, F16.9
Littérature ou texte de référence, à confirmer à la source primaire
Texte du règlement ; supervision et listes d’agrément à revérifier.
GENIUS Act (stablecoins, États-Unis)
Loi promulguée en juillet 2025 ; règles d’application en cours de définition
F6.6, F16.9
À sourcer
À revérifier avant usage.
Solvabilité II révisée
Nouvelles règles applicables à partir de janvier 2027
F2.10, F19.10
À sourcer
À revérifier.
OPCVM : règle 5/10/40
Plafonds de concentration
F9.9
À sourcer
Version applicable à confirmer.
Pilier 2 OCDE
Taux effectif minimal de 15 %
F18.11
Littérature ou texte de référence, à confirmer à la source primaire
Transpositions par juridiction.
Incoterms
Version 2020 : 11 règles (EXW, FCA, FAS, FOB, CFR, CIF, CPT, CIP, DAP, DPU, DDP)
F18.9
Littérature ou texte de référence, à confirmer à la source primaire
Version dans l’entrée.
Libor
Cessation des panels USD en juin 2023 ; spreads de repli ISDA pour contrats hérités
F16.3
Littérature ou texte de référence, à confirmer à la source primaire
Paramétrage par contrat.
Règle des 4 % (Bengen)
Taux de retrait initial historique
F9.5
Littérature ou texte de référence, à confirmer à la source primaire
Pas une garantie ; Monte Carlo.
Volatility drag
≈ σ²/2 par an sur le rendement géométrique
F1.5, F9.9
Littérature ou texte de référence, à confirmer à la source primaire
Approximation.
Écart Act/360 vs Act/365
≈ 1,4 % relatif sur les intérêts
F1.1
Littérature ou texte de référence, à confirmer à la source primaire
365/360 − 1.
Semi-élasticités budgétaires
Dépendent du pays et de la période
F15.3, F17.6
À sourcer
À sourcer par pays.
Élasticités d’Armington
Très variables selon l’agrégation
F18.3, F18.5
À sourcer
Sensibilité obligatoire.
Taux d’actualisation social
ρ = δ + η·g ; valeurs de δ, η à sourcer par juridiction
F13.8
À sourcer
—
Valeur statistique de la vie
Paramètre propre à chaque juridiction
F13.8
À sourcer
—
Coefficients de la règle de Taylor
0,5 et 0,5 dans la version de 1993
F17.1
Littérature ou texte de référence, à confirmer à la source primaire
Variantes à documenter.
Effets du QE par tranche
Estimations de la littérature, très hétérogènes
F17.3
À sourcer
—
Seuil de dépeg des stablecoins
Définition de l’écart à documenter
F6.6
Convention AQE à décider
—
Partie H — Formulaire des calculs clés
Formules de référence par famille avec leurs conditions de validité. Les définitions complètes (conventions, unités, cas limites) figureront dans les fiches.
Famille
Formule
Expression
Conditions et pièges
F1
Taux effectif
(1 + i/m)^m − 1
Périodicité et composition explicites
F1
Capitalisation continue
VF = VP·e^(rT)
Taux continu ≠ taux effectif
F1
VAN
Σ CF_t / (1 + r)^t
t = 0 ou t = 1 à figer
F1
Gordon
VP = CF₁ / (r − g)
g < r obligatoire
F1
Annuité constante
PMT = r·VP / (1 − (1 + r)^−n)
Cas r → 0 : PMT = VP / n
F1
Fisher exact
1 + r_réel = (1 + r_nominal)/(1 + π)
Pas de soustraction simple
F1
Rendement en devise
(1 + r_loc)(1 + r_fx) − 1
Terme croisé
F1
Forward
F = S·e^((r − q)T)
q : dividende ou rendement de portage
F1
Parité call-put
C − P = S·e^(−qT) − K·e^(−rT)
Options européennes
F1
Volatility drag
g ≈ μ − σ²/2
Approximation
F2
Dupont
ROE = marge nette × rotation des actifs × levier
Version 5 facteurs pour la fiscalité et les intérêts
F2
Croissance soutenable
g = ROE × (1 − payout)
Structure financière constante
F2
Cycle de conversion de trésorerie
CCC = DIO + DSO − DPO
Moyennes de période
F2
Degré de levier opérationnel
DOL = marge sur coût variable / EBIT
Coûts supposés linéaires
F3
WACC
E/(D+E)·Ke + D/(D+E)·Kd·(1 − t)
Valeurs de marché, structure cible
F3
Coût des fonds propres (CAPM)
Ke = r_f + β·ERP
Même devise et durée
F3
Bêta endetté (Hamada)
β_L = β_U·(1 + (1 − t)·D/E)
Dette sans risque supposée
F3
Valeur terminale de Gordon
VT = FCF_{n+1} / (WACC − g)
g < WACC ; g ≤ croissance nominale potentielle
F3
Value driver
VT = NOPAT_{n+1}·(1 − g/RONIC) / (WACC − g)
RONIC → WACC (fade)
F3
Graham Number
√(22,5 × BPA × ANPA)
Actifs tangibles
F4
TERP
(P·N + S·n)/(N + n)
Augmentation de capital avec droits
F4
Amihud
moyenne de ∣r∣ / volume en valeur
Illiquidité
F4
Rendement anormal
AR = R − (α + β·R_m)
Fenêtre d’estimation antérieure
F5
Prix d’une obligation
Σ C/(1 + y)^t + N/(1 + y)^T
Conventions de coupon couru
F5
Duration modifiée
D* = D_Mac / (1 + y/m)
Pas pour options intégrées
F5
Variation de prix
ΔP/P ≈ −D*·Δy + ½·C·Δy²
Petits chocs
F5
Perte attendue
EL = PD × LGD × EAD
Mesure comparable PD / LGD
F5
Spread de crédit
s ≈ λ·(1 − R)
Intensité risque-neutre
F5
Distance au défaut (Merton)
PD = N(−DD)
PD risque-neutre ou réelle selon calibrage
F6
Perte impermanente
IL = 2√r/(1 + r) − 1
r : ratio de prix
F6
Produit constant
x·y = k
AMM de type Uniswap v2
F6
Health factor
Σ(collatéral × seuil de liquidation) / dette
Liquidation si < 1
F6
MVRV
capitalisation / capitalisation réalisée
Indicateur de régime
F6
Rendement réel du staking
nominal − dilution par émission
Hypothèse d’inflation
F7
Coût de portage
F = S·e^((r + u − y)T)
Non stockable : invalide
F7
Ratio de couverture
h* = ρ·σ_S/σ_F
Rendements, pas niveaux
F7
Crack spread 3-2-1
2 × essence + 1 × distillat − 3 × brut
Unités cohérentes
F7
Spark spread
P_élec − heat rate × P_gaz
Heat rate par centrale
F8
CIP
F = S·(1 + i_d)/(1 + i_f)
Basis
F8
Marshall-Lerner
∣ε_X∣ + ∣ε_M∣ > 1
Propriétaire F13.2
F9
Variance du portefeuille
σ_p² = w′Σw
Σ PSD
F9
Contribution au risque
RC_i = w_i·(Σw)_i / σ_p
Somme = σ_p
F9
Ratio de Sharpe
(R_p − R_f)/σ_p
Correction d’autocorrélation
F9
Merton (poids optimal)
w* = (μ − r)/(γ·σ²)
CRRA, GBM
F9
Bonus de rebalancement
≈ ½·(Σ w_i·σ_i² − σ_p²)
Approximation
F10
Intervalle de Wilson
(p + z²/2n ± z·√(p(1−p)/n + z²/4n²))/(1 + z²/n)
Proportions
F10
Z-score robuste
0,6745·(x − médiane)/MAD
Cohérent avec l’écart-type sous normalité
F10
VIF
1/(1 − R_j²)
Multicolinéarité
F10
Bonferroni
α/m
Conservateur
F11
Demi-vie GARCH
ln(0,5)/ln(α + β)
α + β < 1
F11
Durée espérée d’un régime
1/(1 − p_ii)
Markov-switching
F11
Demi-vie OU
ln 2 / θ
Série stationnaire
F12
Nombre de chemins
n = (z·σ/ε)²
Précision cible
F12
Skill score
1 − Perte_modèle / Perte_baseline
Baseline obligatoire
F13
Indice de Lerner
L = (P − C)/P = 1/∣ε∣
Monopole
F13
Cournot symétrique
q* = (a − c)/(b·(n + 1))
P = a − bQ
F13
Incidence d’une taxe
part consommateur = ε_s/(ε_s − ε_d)
ε_d < 0
F13
CLV
m·r/(1 + d − r)
Rétention constante
F13
Taux d’actualisation social
ρ = δ + η·g
Règle de Ramsey
F13
Prime d’Arrow-Pratt
≈ ½·A·σ²
Petits risques
F14
Laspeyres
Σp₁q₀ / Σp₀q₀
Biais de substitution
F14
Paasche
Σp₁q₁ / Σp₀q₁
—
F14
Fisher
√(P_L·P_P)
Superlatif
F14
Annualisation 3 mois
(I_t/I_{t−3})⁴ − 1
Bruyant
F14
Décomposition prix-volume-mix
ΔV = Σq₀Δp + Σp₀Δq + ΣΔpΔq
Terme croisé alloué explicitement
F15
Solow (croissance)
g_Y = α·g_K + (1 − α)·g_L + g_A
Résidu = PTF
F15
Capital en régime permanent
k* = (s/(n + g + δ))^(1/(1 − α))
Solow-Swan
F15
Chômage d’équilibre
u* = s/(s + f)
—
F15
Multiplicateur keynésien
1/(1 − c(1 − t) + m)
Statique
F15
Leontief
x = (I − A)⁻¹·d
Coefficients fixes
F16
Multiplicateur monétaire
m = (1 + c)/(c + r)
Régime de réserves rares seulement
F16
LCR
HQLA / sorties nettes à 30 jours
≥ 100 %
F16
Z-score bancaire
(ROA + E/A)/σ(ROA)
—
F17
Règle de Taylor
i = r* + π + 0,5(π − π*) + 0,5·écart de production
Bandes d’incertitude
F17
Dynamique de la dette
d(t+1) = ((1 + r)/(1 + g))·d(t) − pb(t+1) + ajustement stock-flux
r = taux effectif moyen
F17
Solde primaire stabilisant
pb* = ((r − g)/(1 + g))·d
—
F17
Probabilité de mouvement
(taux implicite − taux actuel)/(taux après − taux actuel)
Primes de risque
F18
CA stabilisant le NIIP
≈ NIIP·g/(1 + g)
g nominal
F18
Protection effective
ERP_j = (t_j − Σ a_ij·t_i)/(1 − Σ a_ij)
Corden
F18
Grubel-Lloyd
1 − ∣X − M∣/(X + M)
Commerce intra-branche
F18
Gains du commerce (ACR)
λ^(−1/ε) − 1
λ part des dépenses domestiques
F18
Contenu en valeur régionale
(VT − VNM)/VT
Règles d’origine
F18
Impôt complémentaire Pilier 2
(15 % − ETR) × bénéfice excédentaire
Par juridiction
F19
VaR paramétrique
μ + z_α·σ (en perte)
Gaussienne : alerte
F19
CVA unilatérale
≈ (1 − R)·Σ EE(t_i)·PD marginale(t_i)
Wrong-way risk
F19
RAROC
(revenus − coûts − perte attendue)/capital économique
—
F20
EOQ
√(2DS/H)
Demande stable
F20
File M/M/1
ρ = λ/μ ; L = ρ/(1 − ρ) ; W = 1/(μ − λ)
ρ < 1
F20
PERT
(a + 4m + b)/6 ; variance ((b − a)/6)²
Estimations calibrées
F20
Newsvendor
Q* = F⁻¹(C_u/(C_u + C_o))
—
F20
Valeur de la solution stochastique
VSS = EEV − RP
—
F20
Condition de Feller
2κθ ≥ σ²
Positivité de la variance (CIR, Heston)
Partie I — Audit de cohérence et points ouverts
Relecture croisée des vingt familles : doublons, outils sans propriétaire unique, références erronées. Chaque ligne propose une résolution à valider.
N°
Sujet
Constat
Proposition
Priorité
1
Protocoles de validation
Trois lieux : F4.6 (signaux), F12.13 (simulateurs), F19.4 (mesures de risque)
Un protocole unique de validation dans F19, qui s’appuie sur F10.4 et F10.5 ; F4.6 et F12.13 l’instancient
Haute
2
Frontière F2.10 / F16.4
Ratios bancaires cités des deux côtés
F16.4 propriétaire ; F2.10 renvoie
Haute
3
Frontière F13.8 / F17.7
Évaluation de politiques et coût-bénéfice sur les deux familles
F13.8 propriétaire de la méthode (VAN sociale, externalités) ; F17.7 applique aux mesures budgétaires
Haute
4
Référence inexistante
Le filtre HP était annoncé appelé par un « F15.12 » qui n’existe pas
Corrigé : F15.3 et F15.10
Haute
5
Bêta
Cinq occurrences : F3.1, F4.1, F6.2, F9.1, F10.6
Propriétaire F10.6 (estimation) ; Hamada en F3.1 et Dimson en F4.1 sont des variantes qui appellent F10.6
Haute
6
EWMA
Présent en F4.1, F11.4, F19.3
Propriétaire F11.4
Moyenne
7
HHI
F4.8, F9.1, F13.5, F18.6, F18.7, F19.7
Un seul outil N1 (somme des carrés des parts) ; seuils réglementaires uniquement en F13.5
Moyenne
8
Gini
F6.3 et F13.8
Un seul outil ; propriétaire F13.8
Basse
9
Taux réel / Fisher
F1.5 et F1.8
Propriétaire F1.8
Basse
10
Black-Litterman
F9.2 (rendements attendus) et F9.4 (méthodes)
Méthode en F9.4 ; F9.2 renvoie
Basse
11
Probit de récession
F12.8 et F15.3
Méthode en F12.8 ; F15.3 appelle
Moyenne
12
Kelly
F9.4 et F9.9
Formule en F9.4 ; F9.9 appelle
Basse
13
Registre des préconditions
Tests répartis dans F10.4, F11.2, F11.8, F11.10
Un registre unique référençant ces tests, avec identifiant, hypothèse testée et code d’échec
Haute
14
Options réelles
F12.12 ; F3 n’en parle pas explicitement
F12.12 propriétaire ; F3 ajoute un renvoi pour les entreprises sans flux prévisibles
Moyenne
15
Nowcasting
F11.11, F12.8, F15.8
Moteur en F12.8 ; F11.11 fournit MIDAS et DFM ; F15.8 les indicateurs
Moyenne
16
Shapley
F13.6, F14.11, F19.10, F20.8
Propriétaire F13.6 ; les autres appellent
Basse
17
IRRBB
Duration en F5.2 ; IRRBB en F16.4
F16.4 propriétaire ; appelle F5.2
Basse
18
Dynamique d’un ratio de stock
Dette publique (F17.6) et NIIP (F18.8) ont la même forme
Un outil N1 générique paramétré (stock / PIB) ; applications séparées
Moyenne
19
Annualisation
252 en F4, 365 en F6, autres ailleurs
Table de décision unique de F1.1 par classe d’actifs
Haute
20
Drawdown
Listé en F4.1 et F6.2
Propriétaire F19 ; retirer des listes de F4 et F6
Basse
21
Heuristiques
Étiquetage hétérogène (Stock-to-Flow, COT, Baltic, ECI, ratio cuivre/or…)
Un drapeau « heuristique » dans l’enveloppe ; liste fermée maintenue
Moyenne
22
Périmètres à valider
Voir tableau suivant
Décision humaine avant la phase de fiches
Haute
I.2 Périmètres à valider
Réf
Notion
Question ouverte
F1.9
Épargne, retraite, actuariat élémentaire
Frontière avec F9.5 (décumulation) et F15.9 (retraites)
F10.9
Apprentissage supervisé
Ne pas créer une 21e famille ; confirmer l’ancrage dans F10
F11.13
Analyse fréquentielle
Utilité réelle pour AQE ?
F13.3
Économie comportementale
Descriptif seulement ; paramètres à sourcer
F16.9
CBDC et paiements
Scénarios uniquement
F17.10
Politiques de l’offre, sociales, climatiques
Couverture partielle de F13
F18.11
Fiscalité internationale
Frontière avec la fiscalité (hors des 20 familles)
F19.8
Risque cyber (FAIR)
Hors cœur quantitatif ?
F19.14
Risques émergents (climat, géopolitique)
Heuristiques, indices à publier avec sensibilité
F6
Modèles de fondation et RL
Exploratoires : confirmer le statut
Partie J — Plan d’implémentation
J.1 Couches
Couche
Contenu
Pourquoi
Critère de sortie
Couche 0 — Infrastructure
Enveloppe de résultat, codes d’erreur typés, versionnement, journalisation (graines, versions, paramètres), arithmétique décimale, registre de fiches, framework de golden tests
Aucun calcul n’est livrable sans traçabilité
Chaque appel renvoie l’enveloppe complète ; refus typés testés
Couche 1 — Outils N1 les plus partagés
F1.1, F1.2, F1.5, F1.6, F1.10 ; F10.1, F10.4, F10.6, F10.10, F10.11 ; F11.2 et F11.14 ; F12.9 ; F20.1 et F20.11
Ils ont le plus de dépendants
Golden tests, tests de propriétés, tests différentiels sur chaque outil
Couche 2 — Outils et méthodes pivots
F9 (CAPM, Sharpe), F5.1–5.3, F3.2 (DCF), F2.2–2.5, F14.1, F19.2–19.4
Alimentent les moteurs N3 principaux
Cas de référence de la littérature ; robustesse et confidence_status
Couche 3 — Méthodes N2 par famille
Dans l’ordre de la matrice de dépendances
Complètent chaque famille avec contrôles et alternatives
Fiches au statut « vérifié »
Couche 4 — Moteurs N3
Évaluation d’entreprise, risque d’un portefeuille, analyse de l’inflation, diagnostic de série, audit de robustesse
Orchestrent plusieurs méthodes et exposent les écarts
Audit de robustesse (F19.11) passé
Pilote recommandé
Familles 1, 3 et 10 complètes
Elles alimentent la plupart des autres
Gabarit de fiche validé sur ces trois familles
J.2 Définition de « terminé » pour une fiche
	•	Fiche complète selon le gabarit standard (13 champs).
	•	Au moins trois golden tests issus d’une source citée.
	•	Tests de propriétés (monotonie, invariance d’échelle et d’unité, cas limites).
	•	Test différentiel : deuxième implémentation indépendante ou formule fermée.
	•	Codes de refus typés pour chaque précondition.
	•	Limites, alternatives et conditions de bascule documentées.
	•	Constantes et seuils paramétrés, versionnés, datés et sourcés.
	•	Sortie conforme à l’enveloppe, avec robustness et confidence_status.
J.3 Prochaines étapes
	•	Validation du catalogue : marquer chaque méthode « garder », « repousser » ou « supprimer ».
	•	Résolution de l’audit (Partie I) : propriétaires uniques, protocole de validation unique, registre des préconditions.
	•	Fiches pilotes sur les familles 1, 3 et 10 pour éprouver le gabarit.
	•	Couche 0 dans Cursor : enveloppe, codes d’erreur, versionnement, golden tests.
	•	Revérification des constantes « à sourcer » de la Partie G au fil des fiches.
Annexes
Annexe 1 — Acronymes
Sigle
Signification
Sigle
Signification
ACP
Analyse en composantes principales
GARCH
Generalized Autoregressive Conditional Heteroskedasticity
ADF
Augmented Dickey-Fuller
GEKS
Gini-Eltetö-Köves-Szulc
ALM
Asset-Liability Management
GMM
Generalized Method of Moments
AMM
Automated Market Maker
GPD
Generalized Pareto Distribution
ANR / ANCC
Actif net réévalué / actif net comptable corrigé
HAC
Heteroskedasticity and Autocorrelation Consistent
APV
Adjusted Present Value
HHI
Herfindahl-Hirschman Index
ARDL
Autoregressive Distributed Lag
HP
Hodrick-Prescott
ASRF
Asymptotic Single Risk Factor
HQLA
High-Quality Liquid Assets
BEER / FEER
Behavioral / Fundamental Equilibrium Exchange Rate
IIS
Irreducible Infeasible Subsystem
BFR / FRNG
Besoin en fonds de roulement / fonds de roulement net global
IPCH
Indice des prix à la consommation harmonisé
BL
Black-Litterman
IRB
Internal Ratings-Based
BPM6
Balance of Payments Manual, 6e édition
IRRBB
Interest Rate Risk in the Banking Book
BVAR
VAR bayésien
KKT
Karush-Kuhn-Tucker
CAF
Capacité d’autofinancement
LCOE
Levelized Cost of Energy
CAGR
Compound Annual Growth Rate
LCR / NSFR
Liquidity Coverage Ratio / Net Stable Funding Ratio
CAPE
Cyclically Adjusted P/E
LDA
Loss Distribution Approach
CAPM
Capital Asset Pricing Model
LGD / PD / EAD
Loss Given Default / Probability of Default / Exposure at Default
CBDC
Central Bank Digital Currency
LSM
Least-Squares Monte Carlo
CDS
Credit Default Swap
LTM / NTM
Last / Next Twelve Months
CET1
Common Equity Tier 1
MCDA
Multi-Criteria Decision Analysis
CIP / UIP
Parité couverte / non couverte des taux
MCS
Model Confidence Set
CLV
Customer Lifetime Value
MIRR
Modified Internal Rate of Return
CMS
Constant Market Share
MRIO
Multi-Regional Input-Output
CPD
Country-Product-Dummy
NAIRU
Non-Accelerating Inflation Rate of Unemployment
CRRA / CARA
Constant Relative / Absolute Risk Aversion
NIIP
Net International Investment Position
CVA
Credit Valuation Adjustment
OAS
Option-Adjusted Spread
DCF
Discounted Cash Flow
OIS
Overnight Index Swap
DDM
Dividend Discount Model
PBO
Probability of Backtest Overfitting
DEA
Data Envelopment Analysis
PME
Public Market Equivalent
DFM
Dynamic Factor Model
PPA
Parité de pouvoir d’achat
DiD
Différence de différences
PPML
Poisson Pseudo-Maximum Likelihood
DSA
Debt Sustainability Analysis
PSI
Population Stability Index
DSCR
Debt Service Coverage Ratio
PVM
Prix-volume-mix
DV01
Dollar Value of 1 basis point
RWA
Risk-Weighted Assets
ECL
Expected Credit Loss
SAA / TAA
Strategic / Tactical Asset Allocation
EE / EPE / PFE
Expected Exposure / Expected Positive Exposure / Potential Future Exposure
SOTP
Sum of the Parts
ERC
Equal Risk Contribution
SVAR
VAR structurel
ES
Expected Shortfall
TWR / MWR
Time-Weighted / Money-Weighted Return
ETS
Error, Trend, Seasonal
UFR
Ultimate Forward Rate
EVT
Extreme Value Theory
VaR
Value at Risk
FDV
Fully Diluted Valuation
VAN / TRI
Valeur actuelle nette / taux de rentabilité interne
FFO
Funds From Operations
VECM
Vector Error Correction Model
FRTB
Fundamental Review of the Trading Book
WACC
Weighted Average Cost of Capital
FTP
Funds Transfer Pricing
YTM
Yield To Maturity
Annexe 2 — Références de cadrage par famille
Famille
Références
F1
Hull ; Fabozzi ; curriculum CFA (mathématiques financières, dérivés)
F2
Normes IFRS ; ouvrages d’analyse financière ; Altman, Ohlson, Piotroski, Beneish, Sloan
F3
Damodaran ; Koller / McKinsey ; Greenwald ; Mauboussin
F4
Fama-French ; Carhart ; Harvey-Liu-Zhu ; López de Prado ; Almgren-Chriss
F5
Fabozzi ; Hull ; Bâle (IRB) ; IFRS 9 ; Duffie-Singleton ; Merton
F6
Burniske ; documents de protocoles ; MiCA ; littérature on-chain (à sourcer)
F7
Schwartz ; Gibson-Schwartz ; Gorton-Rouwenhorst ; Working ; Boons-Prado
F8
Garman-Kohlhagen ; Rogoff ; Lustig-Roussanov-Verdelhan ; Evans-Lyons ; FMI (ARA)
F9
Markowitz ; Black-Litterman ; DeMiguel ; López de Prado ; Brinson ; Lo (2002)
F10
Politis-Romano ; Benjamini-Hochberg ; White ; Hansen ; Clauset et al. ; Hyndman-Fan
F11
Hamilton ; Johansen ; Bai-Perron ; Engle ; Pesaran ; Callaway-Sant’Anna
F12
Hyndman ; Makridakis (M4, M5) ; Andersen ; Longstaff-Schwartz ; Gneiting
F13
Varian ; Mas-Colell ; BLP ; Mincer ; Kaplan-Meier ; Cox
F14
Diewert ; ILO / Eurostat / OCDE (manuels d’indices) ; Konüs ; Fisher
F15
Romer ; Galí ; Walsh ; Solow ; Leontief ; Holston-Laubach-Williams
F16
Bâle / BRI / BCE ; Diamond-Dybvig ; Adrian-Brunnermeier ; Eisenberg-Noe
F17
Taylor ; Woodford ; Gürkaynak-Sack-Swanson ; Bohn ; FMI (DSA)
F18
Feenstra ; Head-Mayer ; Antràs ; Anderson-van Wincoop ; Santos Silva-Tenreyro ; Arkolakis-Costinot-Rodríguez-Clare
F19
McNeil-Frey-Embrechts ; Jorion ; Artzner ; Kupiec ; Christoffersen ; Acerbi-Székely ; SR 11-7
F20
Boyd-Vandenberghe ; Bertsimas ; Winston ; Rockafellar-Uryasev ; Smith-Winkler
