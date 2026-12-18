Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 1 — Vue d’ensemble d’Asset IA

Partie 1 — Vue d’ensemble d’Asset IA

1.1 Mission

Asset IA est un système d’intelligence économique et financière. Il transforme des questions, des données et des informations dispersées en analyses structurées, vérifiables et exploitables. Son but n’est pas de répondre comme un robot de discussion, mais de mener un travail d’analyse de bout en bout : comprendre la demande, rechercher, mobiliser les connaissances, calculer, tester des hypothèses, vérifier, puis produire une réponse ou un rapport de qualité professionnelle.

Ce qui fait la valeur du système

Elle ne tient pas seulement à la puissance des modèles de langage, mais à la qualité de tout le processus : données fiables, méthodes explicites, calculs reproductibles, connaissances organisées, contrôles rigoureux, restitution professionnelle.

Le système peut s’arrêter, signaler une insuffisance de données ou demander une précision plutôt que produire une analyse peu fiable.

1.2 Les composants et leurs responsabilités

Composant

Rôle

Entrées

Sorties

Ne fait pas

Nature

État

Interface

Reçoit la demande et affiche la réponse

Demande de l’utilisateur

Réponse, rapport

Aucun calcul, aucune connaissance

Application

À définir

Orchestrateur

Analyse l’objectif, choisit les étapes, les outils, les modèles et le niveau de contrôle

Demande, état des registres

Plan de tâches, appels aux composants

Ne contient pas de connaissance ; ne calcule pas

Mixte (règles écrites dans le code)

Conception

Source Data

Récupère et structure les données (API, séries, documents autorisés) avec provenance, date, unités, contexte

Requêtes de données

Jeux de données référencés et horodatés

Ne stocke pas les documents d’étude

Déterministe

Conception

Asset Investigation

Cherche, confronte les explications, cherche les éléments contradictoires, demande des recherches complémentaires

Question, accès à la Library et au Core Knowledge

Études internes, relations proposées, fiches candidates

Ne valide pas ; n’invente aucun chiffre

Modèles de langage et outils

Conception

AQE

Exécute les méthodes mathématiques, statistiques, économiques et financières

Question quantitative, données

Enveloppe de résultat traçable

Ne stocke pas les études ; ne rédige pas

Déterministe

Conception (catalogue rédigé)

AKB — Module 1

Conserve les rapports comportementaux d’Asset Play

Rapports et résultats avec protocole

Rapports versionnés, résultats qualifiés

Ne transforme pas un résultat en connaissance générale

Base de données

Conception ; rapport hebdomadaire Existant

AKB — Module 2

Conserve études internes et externes

Documents, études

Documents indexés, relations, divergences

Ne conserve pas de séries brutes

Base de données et modèles

Conception

AKB — Module 3

Structure les connaissances réutilisables

Études, résultats

Fiches validées, versionnées

Ne copie pas les études

Base de données et revue humaine

Conception

AKB — Module 4

Identifiants, provenance, journal, exécutions, accès, recherche globale, prévisions

Événements de tous les composants

Traçabilité, index, droits

Ne contient pas de connaissance

Base de données

Conception

Validation & Control

Vérifie provenance, calculs, unités, contradictions, hypothèses, concordance conclusions et preuves ; peut bloquer

Sorties des composants

Résultats de contrôle, codes d’erreur

Ne remplace pas la validation humaine

Déterministe (et lectures de contrôle)

Conception

Response Engine

Transforme les résultats validés en réponse ou en rapport

Résultats avec statuts, sources, limites

Réponse, tableau, visualisation, rapport exportable

Ne modifie aucun résultat validé ; ne transforme pas une hypothèse en certitude

Modèle de langage sous contraintes

Conception

Infrastructure commune

Stockage, utilisateurs, autorisations, projets, journalisation, communication

—

Cadre technique

N’est pas une intelligence artificielle

Infrastructure

Supabase envisagé ; plan à vérifier

1.3 Cycle d’une demande

N°

Étape

Ce qui se passe

Composants

Objets créés ou lus

1

Réception

La demande arrive avec son contexte

Interface, orchestrateur

Tâche (task_id)

2

Compréhension

Objectif, type de travail, niveau de qualité attendu

Orchestrateur

Exécution (run) de classification

3

Consultation des connaissances

Recherche dans le Core Knowledge puis la Library

Orchestrateur, AKB

Lectures journalisées

4

Collecte

Données externes si nécessaire

Source Data

Jeux de données référencés

5

Recherche et investigation

Documents, confrontation, contre-arguments

Investigation, Library

Documents, relations, étude interne

6

Calcul

Méthodes choisies par le routage déterministe

AQE

Enveloppes de résultat

7

Validation

Provenance, calculs, unités, contradictions, hypothèses

Validation & Control

Résultats de contrôle

8

Boucle ou arrêt

Nouvelle recherche si anomalie ; arrêt ou question à l’utilisateur si les données sont insuffisantes

Orchestrateur

Codes d’erreur typés

9

Restitution

Réponse ou rapport avec sources, hypothèses, limites, niveaux

Response Engine

Rendu

10

Capitalisation

Étude archivée ; connaissance candidate proposée sous réserve de validation

Library, Core Knowledge

Étude, fiche candidate

11

Archivage de la trace

Manifeste d’analyse, exécutions, coûts

Module 4

Manifeste, journal

1.4 Modèles et modes de qualité

Le rapport d’architecture retient une architecture unique, modulaire, avec trois modes. Les modèles sont choisis selon la tâche. Les noms, versions et identifiants exacts doivent être vérifiés auprès des fournisseurs à l’implémentation (V-AR-01).

Modèle

Rôle retenu

Remarque

Mistral Small 4

Classification, extraction de métadonnées, tâches documentaires simples, préparation de données, routage préliminaire, réponses directes simples

Modèle économique des opérations répétitives

Mistral Large 4

Analyses intermédiaires, synthèse de plusieurs documents, comparaison d’études, tâches agentiques

Préversion publique : ne pas le rendre indispensable avant d’avoir confirmé sa stabilité et ses performances

Claude Sonnet 5.5

Préparation de la recherche, analyse documentaire approfondie, synthèse intermédiaire, comparaison de sources, préparation des rapports, contrôle critique

Niveau intermédiaire principal

Claude Opus 5.5

Analyses complexes, investigations importantes, rapport stratégique, interprétation des résultats de l’AQE, revue critique

Modèle haut de gamme de référence

Claude Fable 5.1

Investigations exceptionnelles, après une tentative sérieuse avec Opus

À vérifier : la documentation actuelle d’Anthropic peut lister une version plus récente (V-AR-01)

Mistral Embed

Embeddings pour la recherche sémantique

Dimension et prise en charge multilingue à confirmer

Mistral OCR 4.1

Extraction de texte des documents qui nécessitent une reconnaissance optique

Seulement pour les scans

Mode

Principe

Contenu

Automatique (défaut)

L’orchestrateur classe la demande, cherche dans l’AKB et choisit le niveau

Question simple : réponse directe ; question avec AKB : recherche ; analyse importante : Sonnet ou Opus ; investigation complexe : Fable si nécessaire ; rapport professionnel : contrôles selon le niveau de risque

Standard

Qualité nécessaire, coût maîtrisé

Small 4 pour les tâches simples ; Large 4 pour certaines tâches intermédiaires après validation ; Sonnet pour les analyses exigeantes ; Opus si les critères d’acceptation ne sont pas atteints

Premium

Qualité maximale sur les travaux à forte valeur

Recherche plus approfondie ; raisonnement principal avec Opus ; examen critique indépendant ; AQE pour les calculs ; révision finale ; Fable si Opus ne suffit pas ; traçabilité renforcée

Règles de routage proposées

Type de tâche

Modèle par défaut

Escalade

Condition d’escalade (proposée)

Classification, métadonnées, routage préliminaire

Mistral Small 4

Mistral Large 4 ou Sonnet

Deux échecs de validation de schéma

Extraction de passages et de tableaux

Mistral Small 4 ou Large 4

Sonnet

Confiance d’extraction sous le seuil ou chiffres non vérifiables

Lecture et synthèse d’un document

Sonnet

Opus

Document technique dense, critères de qualité non atteints

Comparaison d’études et divergences

Sonnet

Opus

Contradictions non résolues ou enjeu élevé

Calcul quantitatif

AQE (aucun modèle de langage)

—

Un modèle de langage ne calcule jamais

Interprétation d’un résultat de l’AQE

Sonnet (Standard), Opus (Premium)

Opus

Résultat ambigu ou enjeu élevé

Rédaction du rapport final

Sonnet (Standard), Opus (Premium)

Opus

Critères d’acceptation non atteints

Revue critique

Modèle différent du producteur

Opus

Aucune garantie d’indépendance : une seconde lecture n’est pas une preuve

Investigation exceptionnelle

Opus

Fable

Tentative sérieuse avec Opus insuffisante

Le routage est écrit dans le backend sous forme de règles explicites. Le prompt n’est jamais le seul mécanisme qui décide du modèle appelé.

1.5 Les invariants du système

N°

Invariant

Statut

Origine

I1

Aucun chiffre inventé : tout calcul s’exécute en code (AQE), jamais dans un modèle de langage

Décidé

Réponses 5, 27 ; règle d’or AQE

I2

Un agent ne cite jamais un chiffre qui ne vient pas d’une enveloppe de résultat

Décidé

Règle d’or AQE

I3

Échec explicite avec codes typés ; aucun repli silencieux

Décidé

AQE F19.13

I4

Immuabilité : un objet publié ne change pas ; correction = nouvelle version

Proposé

Modules 1 à 4

I5

Provenance : tout objet porte source, date, version ; toute référence épingle une version

Décidé

Rapport AKB V1

I6

Trois axes distincts : niveau du résultat, statut de connaissance, confiance

Proposé

Modules 1 et 3

I7

Un agent propose, un humain valide les connaissances importantes, jamais le même acteur

Décidé

Réponse 22

I8

Messages entre agents : données structurées validées par un schéma, lisibles par un humain

Décidé

Réponse 25

I9

Un document, une page ou un journal lu est une donnée, jamais une instruction

Proposé

Modules 2 et 4

I10

Les données de joueurs ne partent jamais chez un fournisseur externe sans autorisation explicite

Décidé

Réponse 23

I11

Les secrets sont des variables d’environnement, jamais dans le dépôt ni les journaux

Proposé

Module 4

I12

Dates en UTC en base, heure de Paris à l’affichage ; un document a trois dates

Proposé

Modules 2 et 4

I13

Les limites et conditions d’API ne sont jamais codées en dur

Proposé

Module 2

I14

Une formule a une seule famille propriétaire

Décidé

AQE

I15

Une prévision est enregistrée avant que son résultat soit connu

Décidé

Réponses 9, 40.12

I16

La validation peut bloquer une sortie ; une hypothèse n’est jamais transformée en fait établi

Décidé

Réponse 40

I17

Les résultats du système ne constituent pas un conseil en investissement

Proposé

AQE ; à valider juridiquement

1.6 Dépendances entre composants et ordre de construction

Composant

Dépend de

Est requis par

Module 4 — socle

Infrastructure

Tous

AQE — couches 0 à 2

Module 4 (exécutions, journal, codes d’erreur)

Intégration, agents, prévisions

Module 1

Module 4 ; rapport existant

Core Knowledge (observations), évaluation

Module 2

Module 4

Core Knowledge, Investigation

Module 3

Modules 2 et 4 ; AQE pour les méthodes

Orchestrateur, Response Engine, AQE

Intégration AQE ↔ AKB

AQE, modules 3 et 4

Agents, prévisions

Source Data

Module 4 (sources, manifestes)

Investigation, prévisions

Investigation

Modules 2, 3, 4 ; Source Data ; AQE

Rapports

Validation & Control

Modules 3 et 4 ; AQE

Tout ce qui sort du système

Response Engine

Validation & Control ; AKB

Interface

Orchestrateur

Tous les composants

Interface

Le plan de la partie 3 suit ce graphe : fondations, AQE, modules 1 à 3, intégration, agents, prévisions, premier produit, durcissement.

1.7 Décisions d’architecture consolidées

N°

Décision

Statut

Origine

A1

Une seule architecture modulaire avec trois modes (Automatique, Standard, Premium)

Décidé

Rapport d’architecture

A2

Les modèles changent sans reconstruire l’AKB, l’AQE ni les règles de validation

Décidé

Rapport d’architecture

A3

Les règles de routage sont dans le backend

Décidé

Rapport d’architecture

A4

Composants déterministes pour les opérations reproductibles ; modèles de langage pour comprendre, extraire, proposer

Décidé

Réponse 27

A5

Le Response Engine est la couche principale d’écriture en langage naturel pour l’humain

Décidé

Réponse 28

A6

Pas de contrainte de prix sur les modèles pour concevoir ; suivi des coûts conservé

Décidé

Réponse 10

A7

Supabase envisagé (Postgres, pgvector, Storage), plan gratuit

Décidé / à vérifier

Réponses 10, 21

A8

Première offre : Research

Décidé

Réponse 14

A9

Français et anglais

Décidé

Réponses 19, 37

A10

Projet Supabase séparé pour l’AKB

Proposé

Module 4

A11

Cadre d’orchestration (sur mesure, LangGraph ou SDK) non arrêté ; critères : traçabilité, coûts, erreurs, maintenance

À décider

Réponse 29

1.8 État actuel

Élément

État

Source

Asset Play (jeu de simulation boursière)

Existant : application codée par l’utilisateur, en début de vie

Réponses

Rapport hebdomadaire AAI v3

Existant : envoi du dimanche par e-mail, automatisé ; étude du 21 octobre 2026 comme référence

Rapport AAI v3

Données de marché

Existant : Marketaux, FRED ; fournisseur des cours à vérifier

Réponses

Supabase

Existant pour Asset Play ; plan, région, extensions à vérifier

Réponses

AQE

Conception : catalogue rédigé, aucun code confirmé

Réponse 34

AKB (quatre modules)

Conception : analyses rédigées

Réponse 34

Orchestrateur, Source Data, Investigation, Validation & Control, Response Engine

Conception

Réponse 34

La première étape de la partie 3 est un audit en lecture seule du dépôt, pour remplacer chaque « Conception » par une vérité constatée.
