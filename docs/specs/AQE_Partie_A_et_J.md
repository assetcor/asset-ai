# Catalogue AQE — parties A et J

Extrait texte du document Word, pour l'IA de code.
Le fichier Word reste la référence de lecture. Les familles (partie B) ne sont pas copiées ici.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`.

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
