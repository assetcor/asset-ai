Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 8 — Registres consolidés

Partie 8 — Registres consolidés

8.1 Points à vérifier, avec l’étape qu’ils bloquent

Tous les points « À vérifier » des modules, plus ceux de l’intégration (V-AR). 52 points. L’IA de code ne comble jamais un de ces points par une hypothèse : elle pose la question avant l’étape indiquée.

Réf

Point

Où chercher

Bloque

V-01

Nature, auteur et code du « contrôle du 22 octobre »

Historique du dépôt, scripts, journaux autour du 22 octobre

S3.1 à S3.7

V-02

Mécanisme de production de la copie (script ?) et propriétaire de la correspondance joueur ↔ sujet

Code et configuration

S3.1 à S3.7

V-03

Fournisseur exact des cours affichés, délai, licence

Configuration et documentation du fournisseur

S3.1 à S3.7

V-04

Historique de cours conservé par le fournisseur ou par le backend

Fournisseur ; tables de cours

S3.1 à S3.7

V-05

Plan, région et extensions du Supabase actuel (pgvector)

Tableau de bord

S3.1 à S3.7

V-06

Les chiffres sont-ils exclusivement calculés par du code ? Un modèle de langage rédige-t-il ?

Pipeline de rapport

S3.1 à S3.7

V-07

Conditions d’utilisation, présence de mineurs, durée de conservation

Documents applicables

S3.1 à S3.7

V-08

Définition du banc de capital (variable, trois références) ; 20 sujets contre 19 portefeuilles

Code du banc

S3.1 à S3.7

V-09

Origine de la règle « égalité : on garde »

Code ou décision de conception

S3.1 à S3.7

V-10

Emplacement et format des études stockées

Base ou fichiers

S3.1 à S3.7

V-11

Planificateur de l’envoi du dimanche

Configuration

S3.1 à S3.7

V-12

Convention de quantile et arrondis utilisés par le rapport

Code des études

S3.1 à S3.7

V-LB-01

Plan, région et extensions (pgvector, version) du Supabase destiné à l’AKB

Tableau de bord Supabase

S1.1, S4.2

V-LB-02

Dimension et prise en charge multilingue de Mistral Embed ; conditions d’utilisation pour documents sous licence

Documentation Mistral

S4.5, S4.10

V-LB-03

Prise en charge de halfvec dans la version de pgvector de Supabase

Documentation Supabase

S4.2, S4.5

V-LB-04

Conditions et limites des API BCE, BRI, OCDE, Banque mondiale, Eurostat, INSEE, Banque de France

Documentation de chaque source

S1.7, S4.11, S7.2

V-LB-05

Conditions de réutilisation de chaque institution (copie du texte, extraits)

Pages de conditions de chaque source

S4.1, S4.11

V-LB-06

Accès et conditions du texte intégral NBER, SSRN, RePEc

Pages de conditions et contact

S4.1, S4.4

V-LB-07

Durcissement éventuel des limites arXiv au 1er octobre 2026

Page officielle des conditions arXiv

S4.3

V-LB-08

Limites de Semantic Scholar, Unpaywall, HAL, EDGAR

Documentation de chaque source

S4.11

V-LB-09

Cadre juridique de la fouille de textes et de données applicable à Asset IA

Avis d’un juriste

S4.1

V-LB-10

Existence d’un corpus de départ (PDF) et d’études internes déjà produites

Utilisateur

S4.9

V-LB-11

Thèmes et public du premier rapport Research

Utilisateur

S4.9, S9.1

V-LB-12

Moyen de dépôt d’un document par l’utilisateur (interface, dossier, e-mail)

Utilisateur

S4.4

V-KN-01

Qui valide en V1 : vous seul, ou un relecteur supplémentaire ? Charge acceptable par semaine

Utilisateur

S5.2

V-KN-02

Interface de revue : écran dédié, tableau de bord de base de données ou autre

Utilisateur, Cursor

S5.3

V-KN-03

Langue canonique des fiches (français ou anglais) et format des clés

Utilisateur

S5.1

V-KN-04

Fréquences de revalidation et nombre minimal de sources par niveau

Utilisateur

S5.2, S5.6

V-KN-05

Place de la documentation des méthodes : Core Knowledge seul, ou copie dans l’AQE

Étude de la relation AQE ↔ AKB

S6.1

V-KN-06

Une méthode peut-elle s’exécuter dans l’AQE si sa fiche n’est pas Validated ?

Décision de conception

S6.5

V-KN-07

Premier rapport Research : thème, pour choisir les vagues d’amorçage

Utilisateur

S5.5, S9.1

V-KN-08

Les fiches K12 peuvent-elles quitter l’AKB (restitution à des tiers) ?

Utilisateur, avis juridique

S5.1

V-KN-09

Plan Supabase, région, pgvector (partagé avec le module 2)

Tableau de bord

S4.2

V-KN-10

Format d’import du catalogue AQE (fichiers existants)

Utilisateur

S5.5

V-GV-01

Outil de développement exact (Cursor) et formats d’instructions pris en charge dans votre version

Documentation de l’outil

S0.3, S7.7

V-GV-02

Cadre des agents et de l’orchestrateur, et lieu d’exécution des tâches planifiées

Décision de conception

S0.2, S1.8, S4.7

V-GV-03

Plan Supabase, sauvegardes, localisation, extension pgvector

Tableau de bord

S1.1, S10.2

V-GV-04

Rôles humains : vous seul ou un relecteur supplémentaire

Utilisateur

S1.5

V-GV-05

Durées de rétention et exigences des futurs clients

Utilisateur

S0.2

V-GV-06

Possibilité de déclencheurs de base de données pour rendre le journal immuable sur votre plan

Documentation Supabase

S1.4

V-GV-07

Mécanisme d’alerte (e-mail, tableau de bord)

Utilisateur

S1.8

V-GV-08

Variable prédite et horizon du premier cas Bitcoin à 24 heures

Utilisateur

S8.1, S8.4

V-GV-09

Source des données observées à l’échéance pour Bitcoin

Source Data

S8.2

V-AR-01

Identifiants et versions exacts des modèles (Anthropic : la version Fable du rapport d’architecture peut être dépassée ; Mistral Large 4 en préversion ; Embed ; OCR)

Documentation de chaque fournisseur

S1.6

V-AR-02

Langage et hébergement du service AQE

Décision (ADR)

S2.1

V-AR-03

Seuils et constantes « à sourcer » du catalogue AQE (partie G)

Sources primaires

S2.5, S2.8, S6.3

V-AR-04

Lieu du registre des méthodes AQE

Décision (ADR)

S6.1

V-AR-05

Cadre d’orchestration : sur mesure, LangGraph ou SDK

Décision (ADR)

S7.1

V-AR-06

Politique de statuts à l’exécution

Décision (ADR)

S6.5

V-AR-07

Langue canonique des fiches et format des clés

Décision (ADR)

S5.1

V-AR-08

Conservation des instantanés de données

Décision (ADR)

S7.2

V-AR-09

Cadre juridique : conseil en investissement, droits d’auteur et fouille de textes, conditions de service des fournisseurs

Avis d’un juriste

S4.1, S9.1

8.2 Index des pièges critiques par étape

100 pièges critiques, classés par étape où ils sont à surveiller. Les pièges élevés et moyens figurent dans les chapitres des modules et du catalogue. Chaque piège critique doit avoir un contrôle ou un test avant que l’étape soit terminée.

Phase 1 — Module 4 (GV)

Réf

Piège critique

Parade

GV-01

Journal d’événements modifiable

Append-only par déclencheur ; chaînage d’empreintes ; vérification quotidienne

GV-02

Objet sans lien vers sa source ou son exécution

Aucun objet publié sans provenance ; refus à l’enregistrement

GV-03

Clé de service exposée côté client ou contrôle de lignes contourné

Clé côté serveur seulement ; RLS sur toutes les tables ; test d’accès

GV-04

Données de joueurs envoyées à un fournisseur externe

Garde d’appels externes selon la classe ; blocage journalisé

GV-05

Prévision modifiée ou enregistrée après le résultat

Horodatage serveur ; immuabilité ; chaînage ; contrôle due_at

GV-06

Validation par le producteur ou par le même modèle

Contrainte en base et dans le workflow

GV-07

Suppression d’un objet référencé

Aucune suppression physique ; dépréciation ; référence épinglée

GV-08

Secrets dans le dépôt, les prompts ou les journaux

Variables d’environnement ; analyse de secrets ; redaction des journaux

S2.2 — AQE F1

Réf

Piège critique

Parade

F1-P01

TRI sur flux non conventionnels

Compter les changements de signe ; basculer sur VAN ou MIRR ; refuser le TRI si non unique

F1-P04

Fonction VAN de type tableur appliquée à un flux initial en t=0

Convention t=0 / t=1 explicite dans l’entrée ; test de référence

F1-P09

Gordon avec g ≥ r

Refus OUT_OF_DOMAIN ; g ≤ borne de croissance nominale potentielle (F15.11)

F1-P13

Moyenne arithmétique pour projeter un rendement composé

Géométrique pour la richesse ; arithmétique pour l’espérance sur une période

F1-P21

Black-Scholes sur options américaines avec dividendes discrets importants

Binomial ou PDE ; alerte au-delà d’un seuil de dividende

S2.3 — AQE F10, F11

Réf

Piège critique

Parade

F10-P04

Z-scores ou statistiques roulantes calculés sur l’échantillon entier

Fenêtres expansives ou roulantes causales

F10-P09

Bootstrap i.i.d. sur séries dépendantes

Block ou stationary bootstrap

F10-P16

Aucune correction des comparaisons multiples

Holm, BH, Deflated Sharpe

F10-P19

OLS sur séries non stationnaires

Tests F11.2 ; cointégration ou différences

F10-P20

Corrélation interprétée comme causalité

Stratégie d’identification explicite

F10-P30

Fuite de données (features futures, normalisation globale)

Pipeline causal

F10-P32

Comblement silencieux des valeurs manquantes

Journal ; refuser ou dégrader explicitement

F10-P34

Données révisées pour simuler le passé

Point-in-time, vintages

F11-P01

Série révisée utilisée pour évaluer ce qu’un modèle aurait prévu

Vintages, données en temps réel

F11-P17

Régression en niveaux sans test de cointégration

Tests F11.2 puis F11.6

F11-P24

Probabilités lissées de Markov-switching en temps réel

Probabilités filtrées seulement

S2.4 — AQE F12

Réf

Piège critique

Parade

F12-P01

Prévision sans baseline ni mesure d’incertitude

Baseline et intervalle obligatoires

F12-P17

Monte Carlo quand une formule fermée exacte existe

Formule fermée

F12-P22

Mélange d’ESG risk-neutral et real-world dans un même calcul

Séparation stricte

S2.5 — AQE F19

Réf

Piège critique

Parade

F19-P02

VaR agrégée par addition

ES principale ; VaR jamais additionnée

F19-P17

Copule gaussienne sans test de dépendance de queue

Sensibilité à la dépendance

F19-P25

Résultat livré sans robustesse ni confidence_status

Champs obligatoires dans l’enveloppe

F19-P28

Repli silencieux en cas d’échec

Échec explicite ; codes typés

S2.6 — AQE F20

Réf

Piège critique

Parade

F20-P03

QP sur matrice non PSD sans correction

Higham ; projection PSD

F20-P20

Problème infaisable renvoyant un résultat dégradé sans le dire

Renvoyer l’IIS (contraintes en conflit)

S2.8 — AQE F2, F3, F5, F9, F14

Réf

Piège critique

Parade

F2-P01

Altman original appliqué à une banque, une assurance ou une société de services

Choisir Z / Z′ / Z″ selon le profil ; refuser hors échantillon ; étiqueter « indice, non preuve »

F2-P06

Ignorer IFRS 16 dans dette nette / EBITDA

Version pre/post IFRS 16 explicite ; EBITDAR pour comparer

F2-P10

Ratios à dénominateur nul ou négatif (ROE avec fonds propres négatifs)

OUT_OF_DOMAIN ou ratio « non significatif »

F3-P01

DCF/FCFF pour une banque ou une assurance

DDM ou excess return (3.7)

F3-P02

Valeur terminale avec g ≥ WACC ou g > croissance nominale potentielle

Refuser ; g ≤ borne F15.11

F3-P03

Valeur terminale > 75-80 % de l’EV sans alerte

Warning obligatoire ; afficher part de la VT et multiples implicites

F3-P13

P/E avec bénéfices négatifs ou proches de zéro

Refuser ; EV/Sales, EV/EBITDA ou DCF

F5-P09

Courbe aux facteurs d’actualisation non décroissants ou forwards négatifs injustifiés

Contrôles obligatoires ; repricing des instruments d’entrée

F5-P18

Copule gaussienne sans test de dépendance de queue

Copules alternatives ; sensibilité (F10.2)

F9-P01

Moyenne historique des rendements comme intrant brut d’optimisation

Black-Litterman, équilibre, shrinkage, optimisation robuste

F9-P02

Covariance d’échantillon quand N est proche de T

Shrinkage, RMT ; contrôle du ratio N/T

F14-P05

Contributions à la croissance par simple soustraction de volumes chaînés

Formule spécifique de contribution

F14-P19

Indexation contractuelle avec valeur recalculée plutôt que publiée

Indice officiel publié ; juridiction paramétrée

Phase 2 — AQE transversaux

Réf

Piège critique

Parade

T-01

Look-ahead bias

Point-in-time, vintages, fenêtres causales ; test de décalage temporel

T-02

Survivorship bias

Univers historique incluant les radiés, délistés, fusionnés

T-03

Données révisées vs temps réel

Bases de vintages ; évaluation en temps réel

T-09

Valeur manquante traitée comme zéro ou comblée en silence

NA explicite ; traitement journalisé dans checks

S-01

Régression fallacieuse

Tests de racine unitaire, cointégration

S-02

Comparaisons multiples, p-hacking, data snooping

Holm, BH, DSR, PBO, White RC

S-03

Surapprentissage

Walk-forward, CV purgée, échantillon réservé

S-04

Fuite de données (leakage)

Pipeline causal ; purge et embargo

S-12

Hypothèse i.i.d. sur séries dépendantes

Block bootstrap ; HAC

M-01

Valeur terminale dominante

Part de la VT affichée ; sensibilité WACC × g

M-02

Taux de croissance ≥ taux d’actualisation

Refus ; bornes F15.11

M-08

VaR non sous-additive, VaR gaussienne

ES principale ; EVT

A-01

Chiffre cité hors enveloppe

Règle d’or : aucun chiffre hors enveloppe

A-02

Constantes réglementaires restituées de mémoire

Registre de constantes daté et sourcé

R-01

Formules et seuils codés en dur

Paramétrage versionné

Phase 3 — Module 1 (AP)

Réf

Piège critique

Parade

AP-01

Comportement ou performance simulée cité comme réel

Drapeau « simulé » dans les métadonnées, repris dans toute restitution

AP-02

Rapport recalculé puis écrasé

Immuabilité, empreinte, nouvelle version

AP-03

Auto-comparaison : rapport comparé à un rapport écrit cinq secondes plus tôt

Rapport de référence explicite ; règle « jour précédent »

AP-04

Résultat établi sur 10 sujets promu en connaissance

Porte de promotion, seuil de 30 sujets, validation humaine

AP-05

Reconstitution d’un passé inventé (cours avant juillet, lignes et cash par décision, rang)

Registre « à collecter » ; valeur absente explicite

Phase 4 — Module 2 (LB)

Réf

Piège critique

Parade

LB-01

Citer un document inexistant ou une référence inventée par un modèle

Toute citation doit résoudre vers un identifiant et un passage de la Library ; Validation & Control bloque sinon

LB-02

Consignes cachées dans un document (injection de commande via le texte d’un PDF ou d’une page)

Un document est une donnée ; aucun texte lu ne déclenche un outil ou ne change des droits

LB-03

Copier ou redistribuer un texte protégé

Classe de licence obligatoire avant récupération ; l’AKB fonctionne sans texte intégral

LB-04

Traiter une préimpression comme évaluée par les pairs

Champ doc_type et peer_reviewed ; niveau T3 affiché partout

Phase 5 — Module 3 (KP)

Réf

Piège critique

Parade

KP-01

Promotion automatique d’un rapport ou d’un résultat en connaissance

Aucune transition vers Validated sans décision humaine datée

KP-02

Fiche séparée de son périmètre (pays, période, juridiction) et lue comme règle universelle

Portée obligatoire pour K06, K07, K08, K11, K12 ; affichée à chaque restitution

KP-03

Fiche sans justification ou avec une source qui ne se résout pas (référence inventée)

Liens de preuve résolus et versionnés avant la revue

KP-04

Validation décorative : un champ « validé » sans critères réels

Checklist des sept critères obligatoire et conservée

KP-05

Un agent valide sa propre proposition, ou un second modèle sert de preuve indépendante

Relecteur humain différent du proposant ; contrainte en base

KP-06

Constante réglementaire périmée présentée comme valide

Expiration et source primaire datées ; déclencheur de revalidation

KP-07

Suppression ou écrasement d’une fiche déjà utilisée

Aucune suppression ; dépréciation avec remplaçant ; version épinglée

KP-08

Règle opérationnelle du système modifiée sans trace

K09 en niveau critique ; journal ; validation humaine

KP-09

Import en masse du catalogue AQE traité comme validé

Statut Candidate, source marquée non validée, vagues successives

Phase 8 — AQE F6 (crypto)

Réf

Piège critique

Parade

F6-P01

Prix d’une seule venue peu liquide ; volumes déclarés sans filtrage

Agrégation multi-venues, VWAP, filtrage

F6-P09

Stock-to-Flow utilisé pour une prévision chiffrée

Heuristique ; interdit en prévision

F6-P12

P/E ou DCF classique sans flux attribués au token

Exiger fee switch, rachats ou distribution réels

F6-P18

Health factor sans scénario de gap d’oracle ni cascade

Simulation de cascade ; marges

S9.2 selon le thème — AQE F4, F7, F8, F13, F15, F16, F17, F18

Réf

Piège critique

Parade

F4-P01

Prix non ajustés des splits et dividendes

Prix ajustés ; contrôle contre les opérations sur titres

F4-P06

Facteurs publiés pris pour acquis

Tests de stabilité, coûts, Deflated Sharpe, seuil t > 3 (F10.5)

F4-P09

Backtest sans contrôle du look-ahead et du survivorship bias

Données point-in-time ; univers historique incluant les radiés

F4-P10

Essai de nombreux indicateurs ou paramètres sans correction

White RC, SPA, Deflated Sharpe, PBO (F10.5)

F7-P01

Contrat continu non ajusté pour un backtest

Back-adjusted ou ratio-adjusted

F7-P16

Stack-and-roll sans plan de liquidité (cas Metallgesellschaft)

Plan de liquidité ; programme en couches

F8-P05

UIP utilisée comme prévision

Interdite comme prévision

F13-P01

OLS prix-quantité sur points d’équilibre

Arbre de sélection ; instrument ou variation exogène ; sinon « non identifié »

F13-P12

HHI sans définition du marché pertinent

Test du monopoleur hypothétique

F15-P05

Output gap ponctuel comme intrant précis

Bande d’incertitude obligatoire

F15-P21

Test de bulle utilisé comme signal de timing

Étiqueter indicateur, pas timing

F16-P09

Formules réglementaires codées en dur

Paramétrage par texte / juridiction / version

F16-P12

Fonds propres comptables pris pour fonds propres économiques

Mark-to-market HTM ; dépôts non assurés ; concentration du financement

F16-P16

Modèle comportemental calibré sur cycle de taux bas appliqué à une remontée rapide

Stress de remontée ; recalibrage

F17-P01

Règle de Taylor comme prédiction de la décision

Comparaison règle / marché / consensus ; bandes

F17-P11

Taux de marché sans risque dans la dynamique de la dette

Taux implicite = intérêts / dette(t−1)

F18-P07

OLS log-linéaire en supprimant les zéros

PPML

8.3 Décisions à prendre, dans l’ordre

ADR

Décision

Options

Recommandation

Bloque

0001

Projet de base de données séparé pour l’AKB

Séparé ; même projet avec schéma séparé

Séparé

S1.1

0002

Plan, région, sauvegardes de l’hébergement

Plan gratuit ; plan payant

À vérifier ; gratuit pour construire

S1.1, S10.2

0003

Langage et hébergement du service AQE

Python en service séparé ; autre

Python

S2.1

0004

Cadre d’orchestration

Sur mesure ; LangGraph ; SDK d’agents

Choisir selon traçabilité, coûts, erreurs, maintenance

S7.1

0005

Rôles humains et relecteur

Vous seul ; un relecteur de plus

À décider

S1.5, S5.2

0006

Registre unique des sources

gov_sources ; ar_sources séparé

gov_sources

S1.7

0007

Langue canonique des fiches et clés

Français ; anglais

À décider

S5.1

0008

Outil et formats d’instructions de l’IA de code

AGENTS.md ; règles de l’outil ; skills

Fichier court + skills ; à vérifier dans l’outil

S0.3

0009

Blocage de l’envoi du rapport si un invariant échoue

Bloquer ; avertir seulement

Bloquer pour les invariants de somme

S3.5

0010

Politique de statuts à l’exécution de l’AQE

Stricte ; marquée

Marquée, stricte pour les paramètres critiques

S6.5

0011

Classes de licence et sources de départ

Voir M2 section 7

Ne pas ingérer de source restreinte

S4.1

0012

Interface de revue des connaissances

Écran dédié ; tableau de bord de base

Écran minimal

S5.3

0013

Conservation : journal, exécutions, instantanés

Durées à fixer

À décider

S1.4, S7.2

0014

Variable prédite et horizon du premier cas Bitcoin

Valeur ; intervalle ; probabilité

Définir avant de coder

S8.4

0015

Canal d’alerte

E-mail ; tableau de bord

À décider

S1.8
