# Catalogue AQE — Famille 1

Extrait texte du document Word, pour l'IA de code.
Le fichier Word reste la référence de lecture.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`.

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
