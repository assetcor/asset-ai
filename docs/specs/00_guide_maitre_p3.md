Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 3 — Plan de réalisation par étapes

Partie 3 — Plan de réalisation par étapes

Chaque étape suit le même gabarit : objectif, raison de sa place, prérequis, références, tâches, livrables, critères d’acceptation, pièges, points à vérifier, prompt pour l’IA de code. Les références désignent : AQE (catalogue), M1 à M4 (modules AKB), Guide (ce document). Les pièges critiques par phase sont indexés en partie 8.2.

Phase

Contenu

Résultat

0

Audit et décisions

État réel connu ; choix bloquants tranchés ; spécifications dans le dépôt

1

Fondations communes (module 4, socle)

Identifiants, registre d’objets, journal, droits, exécutions, passerelle de modèles

2

AQE : socle de calcul

Moteur modulaire, outils de la couche 1, routage déterministe, enveloppe

3

Module 1 : Asset Play Reports

Rapport hebdomadaire archivé, qualifié, comparable

4

Module 2 : Research Library

Sources, ingestion, index, recherche, études internes, divergences

5

Module 3 : Core Knowledge

Fiches validées, revalidation, amorçage

6

Intégration AQE ↔ AKB

Méthodes documentées, constantes datées, résultats archivés

7

Orchestrateur et agents

Système de bout en bout

8

Boucle de prévision

Bitcoin à 24 heures, enregistré et évalué

9

Premier produit Research

Un rapport professionnel de bout en bout

10

Durcissement et évaluation

Sécurité, sauvegardes, coûts, comparaison Standard et Premium

11

Extensions (hors V1)

Offres et sources supplémentaires

Phase 0 — Audit et décisions

S0.1 — Audit du dépôt en lecture seule

Rubrique

Contenu

Objectif

Remplacer chaque « Conception » par un fait constaté.

Pourquoi à ce moment

Tout le plan dépend de l’état réel du code.

Prérequis

Aucun

Références

Guide 1.8 ; M1 12.3 ; M2 14.2 ; M3 14.2 ; M4 18.2 ; prompt d’audit en 9.3

Tâches

Exécuter le prompt d’audit sans rien modifier

Décrire pile, tables, politiques, fonctions, extensions, migrations

Cartographier le pipeline du rapport AAI v3 : copie, études stockées, contrôle du 22 octobre, rendu, envoi

Inventorier API et variables d’environnement (noms seulement)

Lister les tests existants

Livrables

Document d’audit en Markdown, une section par thème

Liste des écarts avec les spécifications

Liste des points « À vérifier » levés

Critères d’acceptation

Chaque affirmation cite un fichier et une ligne

« INTROUVABLE » quand rien n’est trouvé

Aucun secret ni donnée de joueur dans le document

Aucun fichier du dépôt modifié

Pièges à surveiller

AP-27, AP-28, AP-29

À vérifier avant

V-01 à V-12 (module 1) ; V-GV-01 ; V-GV-03

Prompt pour l’IA de code

Exécute l’audit en lecture seule décrit en partie 9.3 et produis le document d’audit.

S0.2 — Décisions bloquantes (ADR)

Rubrique

Contenu

Objectif

Trancher les choix qui bloquent la phase 1.

Pourquoi à ce moment

Éviter que l’IA de code tranche seule.

Prérequis

S0.1

Références

Guide 8.3

Tâches

Reprendre la liste de la partie 8.3

Pour chaque décision : options, recommandation, conséquences

Faire décider le porteur du projet

Écrire un fichier ADR par décision

Livrables

Fichiers docs/decisions/ADR-0001 et suivants

Liste des décisions restantes avec leur échéance

Critères d’acceptation

Aucune étape de la phase 1 ne dépend d’une décision non prise

Chaque ADR cite ses références

Pièges à surveiller

GV-27

À vérifier avant

V-GV-02 ; V-GV-04 ; V-GV-05

Prompt pour l’IA de code

Prépare les ADR de la partie 8.3 en présentant les options. Ne tranche aucune décision.

S0.3 — Spécifications et instructions dans le dépôt

Rubrique

Contenu

Objectif

Mettre les spécifications à portée de l’IA de code.

Pourquoi à ce moment

Elle les lira à chaque étape.

Prérequis

S0.1

Références

M4 9 et annexe A ; Guide partie 9

Tâches

Copier les fichiers Markdown dans docs/specs

Créer AGENTS.md (partie 9.1)

Créer les premiers skills : migration SQL, nouvel adaptateur de source

Vérifier les formats pris en charge par l’outil de développement

Livrables

docs/specs rempli

AGENTS.md

Deux skills

Critères d’acceptation

Une tâche test (ajouter une table factice avec RLS) respecte les invariants

AGENTS.md reste court (environ 60 lignes)

Pièges à surveiller

GV-22, GV-25, GV-26

À vérifier avant

V-GV-01

Prompt pour l’IA de code

Mets en place docs/specs, AGENTS.md et les deux skills décrits, puis exécute la tâche test.

Phase 1 — Fondations communes

Module 4, socle minimal. Ces étapes donnent à tout le reste ses identifiants, sa traçabilité, ses droits et sa passerelle de modèles.

S1.1 — Projet de base de données de l’AKB et environnements

Rubrique

Contenu

Objectif

Créer le projet de l’AKB, séparé d’Asset Play, avec ses environnements et secrets.

Pourquoi à ce moment

Sans base ni secrets, rien ne s’enregistre.

Prérequis

S0.2

Références

M4 10 et 13 ; Guide 2.1 et 2.3

Tâches

Créer un projet de développement et un projet de production

Activer l’extension vectorielle

Définir les variables d’environnement et le fichier d’exemple

Mettre en place l’analyse de secrets

Documenter plan, région, limites

Livrables

Projets configurés

Document d’environnement

Migration initiale

Critères d’acceptation

Une requête serveur réussit

Aucune clé dans le dépôt

Aucun accès par défaut sur les tables

Pièges à surveiller

GV-03, GV-08, GV-30

À vérifier avant

V-GV-03 ; V-LB-01

Prompt pour l’IA de code

Configure le projet et les variables selon M4 section 13, sans écrire aucune clé dans le dépôt.

S1.2 — Conventions et contrats de base

Rubrique

Contenu

Objectif

Poser identifiants, dates, codes d’erreur, enveloppes et messages.

Pourquoi à ce moment

Tous les composants s’appuieront dessus.

Prérequis

S1.1

Références

Guide 2.4 et partie 6 ; M4 3 et 12

Tâches

Écrire les JSON Schema de l’enveloppe de résultat et du message

Générer les types

Implémenter les identifiants par préfixe

Implémenter le module des codes d’erreur typés

Écrire les tests de contrat

Livrables

contracts/

Module d’identifiants

Module d’erreurs

Critères d’acceptation

Un identifiant au mauvais préfixe est refusé (T-GV-01)

Une enveloppe invalide est refusée

Les codes d’erreur sont définis une seule fois

Pièges à surveiller

GV-09, GV-17

À vérifier avant

Aucun

Prompt pour l’IA de code

Écris les schémas de la partie 6 et les modules d’identifiants et d’erreurs, avec leurs tests de contrat.

S1.3 — Registre d’objets, relations et versions

Rubrique

Contenu

Objectif

Référencer les objets de tous les modules sans les dupliquer.

Pourquoi à ce moment

Condition des relations et de la recherche transversale.

Prérequis

S1.2

Références

M4 3, 7, 13

Tâches

Migrations gov_objects et gov_relations

Règles d’immuabilité et de versions épinglées

Fonction d’enregistrement unique

Tâche de réconciliation avec les tables des modules

Tests

Livrables

Migrations

Module d’enregistrement

Tâche de réconciliation

Critères d’acceptation

GC-01 à GC-03

Un écart simulé est détecté par la réconciliation

Pièges à surveiller

GV-02, GV-09, GV-10

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente le registre d’objets selon M4 section 13 avec les contrôles GC-01 à GC-03.

S1.4 — Journal d’événements append-only

Rubrique

Contenu

Objectif

Garder la preuve de ce qui s’est passé.

Pourquoi à ce moment

Aucune traçabilité sans trace fiable.

Prérequis

S1.3

Références

M4 10.5 et 13

Tâches

Migration gov_event_log

Déclencheur interdisant modification et suppression

Calcul de l’empreinte chaînée

Fonction et tâche de vérification

Tests T-GV-02 et T-GV-03

Livrables

Journal

Vérificateur de chaîne

Critères d’acceptation

Toute modification est refusée

Une altération simulée est détectée

Pièges à surveiller

GV-01, GV-38

À vérifier avant

V-GV-06

Prompt pour l’IA de code

Crée le journal chaîné selon M4 section 13. Si les déclencheurs ne sont pas possibles sur le plan, arrête-toi et pose la question.

S1.5 — Rôles, contrôle de lignes et classes de données

Rubrique

Contenu

Objectif

Appliquer la sécurité dès la conception.

Pourquoi à ce moment

Les droits doivent précéder les données.

Prérequis

S1.3

Références

M4 10

Tâches

Matrice de droits par rôle et par composant

Politiques par table

Colonne data_class et classes de données

Garde d’appels externes

Journal des refus

Tests d’accès

Livrables

Politiques

Garde

Tests

Critères d’acceptation

T-GV-05 et T-GV-06

Une table sans politique fait échouer un test

GC-07 à GC-09

Pièges à surveiller

GV-03, GV-04, GV-34, GV-36

À vérifier avant

V-GV-04

Prompt pour l’IA de code

Implémente matrice, politiques et garde selon M4 section 10 avec les tests listés.

S1.6 — Registre des exécutions et passerelle de modèles

Rubrique

Contenu

Objectif

Faire passer tout appel de modèle par un point unique et enregistré.

Pourquoi à ce moment

Coûts, versions et reproductibilité en dépendent.

Prérequis

S1.4, S1.5

Références

M4 4 ; Guide 2.9

Tâches

Migration gov_runs

Module passerelle en huit étapes

Configuration versionnée des alias de modèles

Plafonds et alertes de coût

Tests avec un modèle simulé

Livrables

Passerelle

Configuration des alias

Tests

Critères d’acceptation

Aucun appel sans exécution (T-GV-04)

GC-06

Coût attribué à une tâche

Pièges à surveiller

GV-18, GV-19, GV-20

À vérifier avant

V-AR-01 (identifiants et versions des modèles)

Prompt pour l’IA de code

Implémente la passerelle décrite en Guide 2.9. Demande-moi les identifiants de modèles exacts avant de les écrire.

S1.7 — Registre des sources et tests de santé

Rubrique

Contenu

Objectif

Gérer conditions, limites et état des sources.

Pourquoi à ce moment

Les conditions d’API changent.

Prérequis

S1.5

Références

M4 5 ; M2 3.2

Tâches

Migration gov_sources

Interface commune d’adaptateur

Test de santé minimal

Alerte sur date de vérification dépassée

Livrables

Registre

Squelette d’adaptateur

Critères d’acceptation

T-GV-13

Aucune limite codée en dur

Pièges à surveiller

GV-29, LB-17, LB-18

À vérifier avant

V-LB-04

Prompt pour l’IA de code

Crée gov_sources et l’interface d’adaptateur sans coder de limite d’API en dur.

S1.8 — Surveillance et alertes

Rubrique

Contenu

Objectif

Détecter les tâches qui échouent en silence.

Pourquoi à ce moment

Un moissonnage arrêté ne doit pas passer inaperçu.

Prérequis

S1.4, S1.7

Références

M4 8

Tâches

Tâches planifiées : chaîne d’empreintes, réconciliation, occupation, maintien en activité

Battements

Canal d’alerte

Livrables

Tâches

Alertes

Critères d’acceptation

T-GV-12

GC-16

Pièges à surveiller

GV-28, GV-30

À vérifier avant

V-GV-07 ; V-GV-02

Prompt pour l’IA de code

Implémente les tâches et les battements de M4 section 8 ; demande le canal d’alerte.

Phase 2 — AQE : socle de calcul

Les familles et leurs outils sont dans le catalogue AQE. L’ordre suit la partie « plan d’implémentation par couches » : couche 0, couche 1, couche 2.

S2.1 — Squelette du moteur

Rubrique

Contenu

Objectif

Structurer un moteur modulaire où chaque méthode a sa fiche, son code et ses tests.

Pourquoi à ce moment

Avant d’écrire des méthodes, il faut leur forme commune.

Prérequis

S1.6

Références

AQE A.3 à A.6 et J

Tâches

Définir le format d’un paquet de méthode (métadonnées, entrées, préconditions, calcul, tests)

Migration aqe_methods

Construction de l’enveloppe de résultat

Enregistrement dans gov_runs

Interface aqe.compute.request et result

Livrables

Registre

Enveloppe

Méthode factice

Critères d’acceptation

La méthode factice renvoie une enveloppe valide avec run_id

Une précondition violée renvoie PRECONDITION_FAILED

Pièges à surveiller

A-05, N-06

À vérifier avant

V-AR-02 (langage et hébergement)

Prompt pour l’IA de code

Construis le squelette selon AQE partie A et Guide partie 5. Ne choisis pas le langage sans ADR.

S2.2 — Couche 1 : finance de base

Rubrique

Contenu

Objectif

Implémenter conventions, actualisation, rendements, courbes et solveurs de racines.

Pourquoi à ce moment

Outils les plus partagés.

Prérequis

S2.1

Références

AQE F1.1, F1.2, F1.5, F1.6, F1.10

Tâches

Conventions de taux, bases de jours, calendriers

VAN, TRI, XNPV, XIRR, MIRR

Rendements et conversions

Interpolation de courbe

Solveurs Newton, Brent, bissection

Tests de référence, de propriétés et différentiels

Arithmétique décimale pour les montants

Livrables

Outils F1 et tests

Critères d’acceptation

Gordon avec g supérieur ou égal à r : OUT_OF_DOMAIN

TRI non unique détecté

Années bissextiles correctes

Cas manuels reproduits

Pièges à surveiller

Critiques de F1 (8.2)

À vérifier avant

V-12 (convention de quantile)

Prompt pour l’IA de code

Implémente les outils F1 listés avec cas de référence, tests de propriétés et différentiels.

S2.3 — Statistique et séries

Rubrique

Contenu

Objectif

Fournir statistique descriptive, tests, régression, qualité des données, graines, racines unitaires et pipeline de séries.

Pourquoi à ce moment

Le registre de préconditions en dépend.

Prérequis

S2.2

Références

AQE F10.1, F10.4, F10.6, F10.10, F10.11, F11.2, F11.14

Tâches

Statistique descriptive avec convention de quantile figée

Registre de tests de préconditions

Régression et diagnostics

Traitement des valeurs manquantes sans comblement silencieux

Gestion des graines

ADF, KPSS, lecture conjointe

Pipeline en sept étapes

Livrables

Outils F10 et F11 ; registre de préconditions

Critères d’acceptation

Aucun comblement silencieux

Lecture ADF + KPSS en matrice 2×2

Reproductibilité par graine

Pièges à surveiller

Critiques de F10 et F11 (8.2)

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente F10 et F11 selon le catalogue ; chaque test enregistre son code d’échec dans le registre.

S2.4 — Simulation

Rubrique

Contenu

Objectif

Fournir le Monte Carlo avec réduction de variance et validation.

Pourquoi à ce moment

Utilisé par valorisation, retraite, risque.

Prérequis

S2.3

Références

AQE F12.9, F12.13

Tâches

Générateurs et graines

Erreur standard et nombre de chemins

Réduction de variance

Schémas de discrétisation adaptés

Tests contre formules fermées

Livrables

Moteur de simulation et tests

Critères d’acceptation

Comparaison à une formule fermée

Reproductibilité

Nombre de chemins calculé pour une précision cible

Pièges à surveiller

Critiques de F12 (8.2)

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente F12.9 et sa validation F12.13 avec comparaison aux formules fermées.

S2.5 — Risque et robustesse

Rubrique

Contenu

Objectif

Fournir mesures de risque, backtests de risque, robustesse, tests de propriétés et erreurs typées.

Pourquoi à ce moment

Le statut de confiance de tout résultat en dépend.

Prérequis

S2.4

Références

AQE F19.2 à F19.4, F19.11 à F19.13

Tâches

VaR et ES par plusieurs méthodes

Backtests (Kupiec, Christoffersen)

Sensibilité locale et globale

confidence_status avec composantes

Codes de refus typés

Livrables

Outils F19 ; champs robustness et confidence_status

Critères d’acceptation

L’ES est la mesure principale

La VaR n’est jamais additionnée

Chaque refus porte un code typé

Pièges à surveiller

Critiques de F19 (8.2)

À vérifier avant

V-AR-03 (seuils réglementaires à sourcer)

Prompt pour l’IA de code

Implémente F19 selon le catalogue ; les seuils viennent d’un registre paramétré, pas du code.

S2.6 — Optimisation et certificats

Rubrique

Contenu

Objectif

Résoudre avec statut, certificat et vérification indépendante.

Pourquoi à ce moment

Utilisé par portefeuille, calibration, arrêt de risque.

Prérequis

S2.3

Références

AQE F20.1, F20.11

Tâches

Classification des problèmes

Arbre de sélection du solveur

Statut et certificat

Vérification hors solveur

Diagnostic d’infaisabilité

Livrables

Outils F20

Critères d’acceptation

Un problème infaisable renvoie les contraintes en conflit

Résultat vérifié hors solveur

Pièges à surveiller

Critiques de F20 (8.2)

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente F20.1 et F20.11 ; aucun résultat sans certificat.

S2.7 — Routage déterministe

Rubrique

Contenu

Objectif

Choisir la méthode par un pipeline déterministe, pas par le modèle.

Pourquoi à ce moment

C’est ce qui rend le moteur vérifiable.

Prérequis

S2.3, S2.5

Références

AQE A.4 ; F10.4

Tâches

Qualification de la question

Inventaire des données

Filtrage par préconditions via le registre

Classement et conservation des alternatives

Explicabilité : méthodes écartées et raisons

Livrables

Routeur

Critères d’acceptation

Une méthode dont une précondition bloquante échoue est écartée avec la raison

Le routeur ne dépend d’aucun modèle de langage

Pièges à surveiller

A-05

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente le routeur en six étapes de AQE A.4.

S2.8 — Méthodes pivots (couche 2)

Rubrique

Contenu

Objectif

Implémenter les méthodes qui alimentent les moteurs principaux.

Pourquoi à ce moment

Premier rapport et valorisation.

Prérequis

S2.7

Références

AQE F9, F5.1 à 5.3, F3.2, F2.2 à 2.5, F14.1

Tâches

CAPM, Sharpe, contributions au risque

Prix et duration des obligations, courbe

DCF avec valeur terminale et contrôles

Agrégats et ratios financiers

Formules d’indices

Livrables

Méthodes et cas de référence

Critères d’acceptation

Cas de la littérature reproduits

Valeur terminale : alerte si part supérieure au seuil

Chaque méthode renvoie une enveloppe complète

Pièges à surveiller

Critiques de F2, F3, F5, F9, F14 (8.2)

À vérifier avant

V-AR-03

Prompt pour l’IA de code

Implémente les méthodes pivots une par une, chacune avec ses cas de référence ; arrête-toi si un seuil n’est pas sourcé.

Phase 3 — Module 1 : Asset Play Reports

S3.1 — Cartographie du pipeline du rapport

Rubrique

Contenu

Objectif

Comprendre comment le rapport AAI v3 est réellement produit.

Pourquoi à ce moment

Les contrats dépendent des faits.

Prérequis

S0.1

Références

M1 4 et 12.3

Tâches

Décrire la production de la copie

Localiser les études stockées (tables, format)

Identifier le « contrôle du 22 octobre »

Décrire rendu et envoi

Relever les conventions : quantile, arrondis, fuseau

Livrables

Carte du pipeline

Critères d’acceptation

Chaque étape cite des fichiers

Les inconnues sont listées

Pièges à surveiller

AP-27, AP-28, AP-29

À vérifier avant

V-01 à V-12 (module 1)

Prompt pour l’IA de code

Cartographie le pipeline du rapport en lecture seule ; liste ce qui est introuvable.

S3.2 — Contrat de données du rapport

Rubrique

Contenu

Objectif

Représenter le rapport en JSON validable.

Pourquoi à ce moment

Le JSON est la source de vérité.

Prérequis

S3.1, S1.2

Références

M1 3 et 5

Tâches

JSON Schema du rapport (12 parties, 18 résultats, protocole, niveaux)

Convertir AAI v3 en JSON valide

Transformer les invariants I1 à I17 en tests

Champs lecture permise et interdite

Livrables

Schéma, JSON de référence, tests

Critères d’acceptation

AAI v3 converti valide

Les invariants passent

Pièges à surveiller

AP-11, AP-21

À vérifier avant

V-12

Prompt pour l’IA de code

Écris le schéma du rapport et convertis AAI v3 ; fais passer les invariants de M1 section 11.1.

S3.3 — Tables et dépôt immuable

Rubrique

Contenu

Objectif

Stocker rapports, études et résultats sans possibilité d’écrasement.

Pourquoi à ce moment

Immuabilité des rapports publiés.

Prérequis

S3.2, S1.3

Références

M1 5.6 ; Guide 6.5

Tâches

Migrations ap_*

Dépôt en création seule

Empreinte

Idempotence

Livrables

Tables et module de dépôt

Critères d’acceptation

T1 à T3 du module 1

Ré-ingestion identique sans doublon

Pièges à surveiller

AP-02, AP-21

À vérifier avant

V-GV-03

Prompt pour l’IA de code

Crée les tables ap_* de la partie 6.5 et le dépôt immuable.

S3.4 — Ingestion automatique et rendu HTML

Rubrique

Contenu

Objectif

Archiver chaque rapport du dimanche sans action manuelle.

Pourquoi à ce moment

Le rapport est le premier contenu réel de l’AKB.

Prérequis

S3.3

Références

M1 4 et 7

Tâches

Hook après génération

Dépôt du JSON et du rendu

Liaison à la copie et au protocole

HTML simple avec texte alternatif

Concordance texte et JSON

Livrables

Ingestion automatique

Rendu HTML

Critères d’acceptation

Un rapport hebdomadaire archivé sans action

T11 du module 1

Pièges à surveiller

AP-24, AP-29

À vérifier avant

V-11

Prompt pour l’IA de code

Branche l’archivage après la génération existante sans modifier le calcul ni l’envoi actuels.

S3.5 — Contrôles d’entrée et blocage avant envoi

Rubrique

Contenu

Objectif

Empêcher l’envoi d’un rapport incohérent.

Pourquoi à ce moment

Décision P-10 du module 1.

Prérequis

S3.4

Références

M1 11 ; décision P-10

Tâches

Contrôles CK-01 à CK-12

Codes d’erreur typés

Blocage avant envoi si un invariant échoue

Journalisation

Livrables

Contrôles

Critères d’acceptation

T8 et T12 du module 1

Message de blocage clair

Pièges à surveiller

AP-30

À vérifier avant

Décision de blocage (À décider)

Prompt pour l’IA de code

Implémente les contrôles ; demande confirmation avant de bloquer l’envoi automatique.

S3.6 — Références, essais et comparaisons

Rubrique

Contenu

Objectif

Rendre les rapports comparables.

Pourquoi à ce moment

Éviter les auto-comparaisons.

Prérequis

S3.5

Références

M1 4.4, 6

Tâches

Statut essai et publié

Rapport de référence explicite

Comparabilité des protocoles

Calcul d’éligibilité à la promotion (aucune promotion)

Livrables

Comparaison de rapports

Critères d’acceptation

T4 et T5 du module 1

Refus de comparer deux protocoles différents sans avertissement

Pièges à surveiller

AP-03, AP-18, AP-20

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente références et statut essai ; une comparaison sans référence explicite est refusée.

S3.7 — Registre à collecter et capture datée

Rubrique

Contenu

Objectif

Capturer ce qui manque : cours avant décision, lignes et cash, rangs, récompenses, défis.

Pourquoi à ce moment

Les résultats « Non établi » en dépendent.

Prérequis

S3.4

Références

M1 3.4 et 12 ; décision D-09

Tâches

Table ap_backlog

Spécifier la capture côté Asset Play avec dates

Cours tels que vus par le joueur versus cours de référence

Ne rien reconstituer

Livrables

Registre

Spécification de capture

Critères d’acceptation

Chaque résultat Non établi renvoie à un élément à collecter

Pièges à surveiller

AP-05, AP-13, AP-15

À vérifier avant

V-03, V-04

Prompt pour l’IA de code

Spécifie la capture datée sans modifier Asset Play ; demande le fournisseur des cours.

Phase 4 — Module 2 : Research Library

S4.1 — Politique de licence et sources de départ

Rubrique

Contenu

Objectif

Fixer ce qui peut être stocké et quelles sources viser.

Pourquoi à ce moment

Aucune ingestion sans classe de licence.

Prérequis

S1.7

Références

M2 3 et 7

Tâches

Classes de droits

Classement provisoire des sources de départ

Premières sources : arXiv, Crossref, OpenAlex, institutions T1

Points juridiques à faire valider

Livrables

Politique de licence

Liste de sources de départ

Critères d’acceptation

Chaque source a une classe de licence et une date de vérification

Pièges à surveiller

LB-03, LB-40

À vérifier avant

V-LB-05, V-LB-06, V-LB-09

Prompt pour l’IA de code

Prépare la politique de licence ; n’ajoute aucune source restreinte.

S4.2 — Tables et stockage

Rubrique

Contenu

Objectif

Créer les tables de la Library et les espaces de fichiers.

Pourquoi à ce moment

Base de l’ingestion.

Prérequis

S1.5

Références

M2 5

Tâches

Migrations ar_*

Espaces de fichiers avec limites (1 Go, 50 Mo par fichier sur le plan gratuit)

Politiques de lignes

Suivi d’occupation

Livrables

Migrations

Stockage

Critères d’acceptation

Tables avec RLS

Alerte d’occupation

Pièges à surveiller

LB-29, LB-30

À vérifier avant

V-LB-01, V-LB-03

Prompt pour l’IA de code

Crée les tables du module 2 selon M2 section 5.5.

S4.3 — Adaptateurs de métadonnées

Rubrique

Contenu

Objectif

Interroger Crossref, OpenAlex et arXiv de façon fiable.

Pourquoi à ce moment

Les métadonnées sont plus sûres venant des API.

Prérequis

S4.2

Références

M2 3.2

Tâches

Crossref : adresse mailto, limites 5 et 10 requêtes par seconde pour un enregistrement, 1 et 3 pour les listes

OpenAlex : clé obligatoire, budget quotidien surveillé

arXiv : une requête toutes les 3 secondes, une seule connexion

Identification et dédoublonnage

Trois dates par document

Livrables

Trois adaptateurs et tests

Critères d’acceptation

T-LB-01 à T-LB-03

Aucun doublon

Limites respectées (CK-LB-13)

Pièges à surveiller

LB-06, LB-08, LB-17, LB-18

À vérifier avant

V-LB-07

Prompt pour l’IA de code

Écris les adaptateurs avec un limiteur central ; relis les conditions des sources avant de coder.

S4.4 — Ingestion de documents (texte natif)

Rubrique

Contenu

Objectif

Récupérer, extraire et structurer les documents autorisés.

Pourquoi à ce moment

Alimente l’index.

Prérequis

S4.3, S4.1

Références

M2 4 et 5

Tâches

Vérification de licence avant récupération

Extraction du texte natif

Sections, passages, tableaux

Méthode et confiance d’extraction

Limites de taille et de temps

Livrables

Ingestion

Critères d’acceptation

T-LB-06

T-LB-09

Citation retrouvable à la page

Pièges à surveiller

LB-03, LB-09, LB-13, LB-32

À vérifier avant

V-LB-06

Prompt pour l’IA de code

Implémente l’ingestion pour les classes autorisées ; ne stocke aucun texte intégral d’une classe restreinte.

S4.5 — Indexation hybride et registre d’embeddings

Rubrique

Contenu

Objectif

Retrouver par sens et par terme exact.

Pourquoi à ce moment

Recherche pour les agents.

Prérequis

S4.4

Références

M2 8 ; M4 6

Tâches

Index plein texte et vectoriel

Registre des modèles d’embedding

Estimation de capacité mesurée sur de vrais documents

Option de demi-précision

Livrables

Index

Registre

Critères d’acceptation

T-LB-11

T-LB-15

Modèle enregistré par vecteur

Pièges à surveiller

LB-12, LB-14, LB-29

À vérifier avant

V-LB-02, V-LB-03

Prompt pour l’IA de code

Implémente l’index ; confirme dimension et prise en charge multilingue avant de fixer le type.

S4.6 — Interface de recherche pour les agents

Rubrique

Contenu

Objectif

Fournir la recherche avec périmètre et avertissements.

Pourquoi à ce moment

Utilisée par l’investigation.

Prérequis

S4.5

Références

M2 8.5 ; Guide 6.3

Tâches

Messages library.search

Filtres obligatoires

Périmètre couvert

Relations et divergences jointes

Livrables

Interface

Critères d’acceptation

T-LB-10

T-LB-12

Aucun document rétracté par défaut

Pièges à surveiller

LB-01, LB-12

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente les messages library.search.request et result selon M2 section 8.5.

S4.7 — Études internes et dossier de preuves

Rubrique

Contenu

Objectif

Enregistrer les études avec leurs preuves.

Pourquoi à ce moment

Capitalisation du travail d’investigation.

Prérequis

S4.6

Références

M2 10 ; Guide partie 5

Tâches

Table ar_internal_studies

Statuts d’étude

Dossier de preuves

Enveloppes AQE jointes

Refus d’une étude chiffrée sans enveloppe

Livrables

Enregistrement d’études

Critères d’acceptation

T-LB-14

Terminée n’est pas validée

Pièges à surveiller

LB-25, LB-26

À vérifier avant

V-GV-02

Prompt pour l’IA de code

Implémente l’enregistrement des études selon M2 section 10.

S4.8 — Relations, divergences et surveillance

Rubrique

Contenu

Objectif

Relier les études et surveiller rétractations et nouvelles versions.

Pourquoi à ce moment

Une divergence est une information.

Prérequis

S4.7

Références

M2 9

Tâches

Relations proposées par agents, validées par l’humain

Objet divergence avec causes

Surveillance Crossref et arXiv

Livrables

Relations, surveillance

Critères d’acceptation

T-LB-07

T-LB-13

Pièges à surveiller

LB-05, LB-24, LB-39

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente relations et divergences ; aucune relation n’est validée par un agent.

S4.9 — Corpus de départ et jeu de questions

Rubrique

Contenu

Objectif

Charger 30 à 50 documents et mesurer la recherche.

Pourquoi à ce moment

Sans mesure, on ne sait pas si la recherche fonctionne.

Prérequis

S4.6

Références

M2 3.4 et 13.3

Tâches

Choisir les documents selon les critères de M2 3.4

Écrire 30 questions bilingues avec réponses connues

Mesurer le rappel et l’exactitude des citations

Livrables

Corpus et jeu de questions

Critères d’acceptation

Citations exactes à 100 %

Rappel mesuré et noté

Pièges à surveiller

LB-21, LB-22

À vérifier avant

V-LB-10, V-LB-11

Prompt pour l’IA de code

Demande le thème du premier rapport avant de choisir les documents.

S4.10 — OCR conditionnel

Rubrique

Contenu

Objectif

Lire les documents scannés seulement quand nécessaire.

Pourquoi à ce moment

Évite coûts et erreurs inutiles.

Prérequis

S4.4

Références

M2 4

Tâches

Détection du texte natif

OCR des scans

Confiance enregistrée et chiffres marqués non vérifiés

Livrables

OCR

Critères d’acceptation

T-LB-05

T-LB-06

Pièges à surveiller

LB-09, LB-31

À vérifier avant

V-LB-02

Prompt pour l’IA de code

Ajoute l’OCR conditionnel ; vérifie la classe de données avant tout envoi.

S4.11 — Sources institutionnelles

Rubrique

Contenu

Objectif

Ajouter BCE, FMI, BRI, OCDE, Banque mondiale, Eurostat, INSEE.

Pourquoi à ce moment

Sources T1 prioritaires.

Prérequis

S4.3

Références

M2 3.2

Tâches

Lire conditions et limites de chaque source

Un adaptateur par source

Classer les licences

Attention à la migration des services du FMI

Livrables

Adaptateurs

Critères d’acceptation

T-LB-04

Conditions relues et datées

Pièges à surveiller

LB-17, LB-20

À vérifier avant

V-LB-04, V-LB-05

Prompt pour l’IA de code

Ajoute les sources une par une ; ne code aucune limite non vérifiée.

Phase 5 — Module 3 : Core Knowledge

S5.1 — Tables, types et clés canoniques

Rubrique

Contenu

Objectif

Créer le socle des fiches de connaissance.

Pourquoi à ce moment

Base des méthodes et constantes.

Prérequis

S1.5, S4.2

Références

M3 3, 4, 8

Tâches

Migrations ck_*

Types K01 à K13 avec champs obligatoires par type

Clés canoniques et alias bilingues

Table de compatibilité type et nature

Livrables

Migrations

Schémas de fiche par type

Critères d’acceptation

KC-01 à KC-04

T-KN-02

Pièges à surveiller

KP-02, KP-15, KP-37

À vérifier avant

V-KN-03 (langue canonique)

Prompt pour l’IA de code

Crée les tables ck_* de M3 section 8.3 ; ne fixe pas la langue canonique sans réponse.

S5.2 — Liens de preuve et workflow de validation

Rubrique

Contenu

Objectif

Faire passer une fiche de proposition à validation par un humain.

Pourquoi à ce moment

La validation est la porte de la connaissance.

Prérequis

S5.1, S4.6

Références

M3 5, 6

Tâches

Liens de preuve versionnés vers documents, passages, études, méthodes

Contrôles automatiques de la fiche

File de revue

Contrainte relecteur différent du proposant

Checklist des sept critères

Journalisation des décisions

Livrables

Workflow

Critères d’acceptation

T-KN-01

T-KN-03

T-KN-04

Seul le workflow peut poser Validated

Pièges à surveiller

KP-01, KP-03, KP-04, KP-05

À vérifier avant

V-KN-01, V-KN-04

Prompt pour l’IA de code

Implémente le workflow ; le statut Validated ne se pose que par une décision enregistrée.

S5.3 — Interface de revue minimale

Rubrique

Contenu

Objectif

Permettre à l’humain de relire et décider.

Pourquoi à ce moment

Sans interface, la validation humaine bloque.

Prérequis

S5.2

Références

M3 5 et 6

Tâches

Liste des candidates par priorité

Affichage de la fiche, des preuves, des contrôles

Checklist et décision

Consignation de l’avis divergent

Livrables

Écran de revue

Critères d’acceptation

Une revue complète réalisée de bout en bout

Pièges à surveiller

KP-27, KP-28

À vérifier avant

V-KN-02

Prompt pour l’IA de code

Construis l’écran le plus simple possible ; demande le support (écran dédié ou tableau de bord).

S5.4 — Récupération des connaissances

Rubrique

Contenu

Objectif

Retrouver une fiche par clé, alias ou recherche.

Pourquoi à ce moment

Utilisée par l’orchestrateur et la restitution.

Prérequis

S5.1

Références

M3 9

Tâches

Récupération par clé et par alias

Recherche hybride sur les énoncés

Filtre de statut par défaut

Désambiguïsation des homonymes

Messages knowledge.get et knowledge.search

Livrables

Récupération

Critères d’acceptation

T-KN-10 à T-KN-12

T-KN-13

Pièges à surveiller

KP-26, KP-34, KP-35

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente la récupération avec les règles de M3 section 9.1.

S5.5 — Amorçage

Rubrique

Contenu

Objectif

Charger les premières fiches depuis le catalogue AQE, en Candidate.

Pourquoi à ce moment

Les premiers rapports ont besoin de règles, constantes et méthodes.

Prérequis

S5.2, S5.4

Références

M3 11.3

Tâches

Vague 1 : règles K09 et constantes K08 du premier rapport

Vagues 2 et 3 : méthodes, formules, limites, définitions

Import en Candidate avec source « non validé »

Cas de référence importés avec chaque méthode

Validation humaine par vagues

Livrables

Fiches candidates puis validées

Critères d’acceptation

T-KN-14

Aucune fiche importée n’est Validated

Pièges à surveiller

KP-09, KP-42

À vérifier avant

V-KN-07, V-KN-10

Prompt pour l’IA de code

Importe en Candidate ; demande le thème du premier rapport pour ordonner les vagues.

S5.6 — Revalidation et dépendances

Rubrique

Contenu

Objectif

Maintenir la fraîcheur des connaissances.

Pourquoi à ce moment

Une date de vérification ne prouve pas l’exactitude.

Prérequis

S5.2

Références

M3 7

Tâches

Déclencheurs : contradiction, rétractation, expiration, dépendance, anomalie

File de revalidation

Graphe de dépendances et analyse d’impact

Livrables

Revalidation

Critères d’acceptation

T-KN-06 à T-KN-08

T-KN-15

T-KN-16

Pièges à surveiller

KP-06, KP-10, KP-20

À vérifier avant

V-KN-04

Prompt pour l’IA de code

Implémente les déclencheurs de M3 section 7.2.

Phase 6 — Intégration AQE ↔ AKB

Cette phase applique la partie 5 du guide. Elle ne démarre qu’une fois l’AQE (phase 2) et les modules 3 et 4 en place.

S6.1 — Contrat d’intégration et identifiants partagés

Rubrique

Contenu

Objectif

Relier méthodes AQE et fiches de connaissance.

Pourquoi à ce moment

Une seule source de vérité par méthode.

Prérequis

S2.1, S5.1

Références

Guide 5.1 à 5.3

Tâches

Table de correspondance method_id et clé de fiche, avec versions

Enveloppe étendue (knowledge_ref, manifest_id, run_id, data_class)

Schémas à jour

Livrables

Contrat et schémas

Critères d’acceptation

Une méthode sans fiche liée est signalée

L’enveloppe étendue passe les tests de contrat

Pièges à surveiller

KP-36

À vérifier avant

V-AR-04 (où vit le registre AQE)

Prompt pour l’IA de code

Implémente la correspondance et l’enveloppe étendue de Guide 5.2 et 5.3.

S6.2 — Les méthodes référencent leurs fiches

Rubrique

Contenu

Objectif

Faire connaître à chaque exécution la fiche utilisée.

Pourquoi à ce moment

Traçabilité de la méthode.

Prérequis

S6.1

Références

Guide 5.4 et 5.8

Tâches

Lecture de la fiche par clé au moment du calcul

Version et statut enregistrés dans l’enveloppe

Alerte lors d’un changement de fiche ou de version de méthode

Tests de référence partagés

Livrables

Référencement

Critères d’acceptation

Concordance fiche et implémentation testée

T-KN-08

Pièges à surveiller

KP-20, KP-21

À vérifier avant

Aucun

Prompt pour l’IA de code

Ajoute la référence de fiche dans l’enveloppe et l’alerte de changement.

S6.3 — Paramètres datés pour l’AQE

Rubrique

Contenu

Objectif

Alimenter l’AQE en constantes à jour.

Pourquoi à ce moment

Les seuils évoluent.

Prérequis

S6.2, S5.5

Références

Guide 5.5

Tâches

Lecture des fiches K08 à une date donnée

Refus ou avertissement si expirée ou contestée

Versions de paramètres dans l’enveloppe

Livrables

Paramètres

Critères d’acceptation

Une constante expirée fait échouer le calcul concerné avec OUT_OF_DOMAIN ou un avertissement selon sa criticité

Pièges à surveiller

KP-06

À vérifier avant

Aucun

Prompt pour l’IA de code

Fais lire les paramètres par l’AQE via knowledge.get avec date de référence.

S6.4 — Résultats AQE vers études et rapports

Rubrique

Contenu

Objectif

Archiver les résultats et migrer les calculs du rapport Asset Play.

Pourquoi à ce moment

Capitalisation et comportement.

Prérequis

S6.3, S3.6

Références

Guide 5.10 ; M1 9.1

Tâches

Enregistrer les enveloppes dans les études internes

Rattacher les calculs du rapport (médiane, quartiles, lots, durées) aux méthodes AQE

Ajouter la sous-section F4.13 (comportement des investisseurs) au catalogue

Comparer les résultats AQE avec ceux du rapport actuel

Livrables

Migration progressive

Critères d’acceptation

Résultats identiques sur AAI v3 ou écart expliqué

Pièges à surveiller

AP-14

À vérifier avant

V-12

Prompt pour l’IA de code

Migre un calcul à la fois ; compare à AAI v3 et signale chaque écart.

S6.5 — Politique de statuts à l’exécution

Rubrique

Contenu

Objectif

Décider si l’AQE exécute une méthode dont la fiche n’est pas validée.

Pourquoi à ce moment

Décision V-KN-06.

Prérequis

S6.2

Références

Guide 5.7

Tâches

Implémenter la politique choisie

Avertissement dans l’enveloppe

Rigueur maximale pour les paramètres critiques

Livrables

Politique et tests

Critères d’acceptation

Cas de fiche non validée testé

Pièges à surveiller

KP-35

À vérifier avant

V-KN-06 (À décider)

Prompt pour l’IA de code

Implémente la politique après décision ; sinon, propose les deux options.

Phase 7 — Orchestrateur et agents

S7.1 — Orchestrateur

Rubrique

Contenu

Objectif

Router les tâches, choisir les modes, plafonner, arrêter.

Pourquoi à ce moment

Il coordonne tous les composants.

Prérequis

S1.6, S5.4, S2.7

Références

Guide 1.3 et 1.4 ; M4 4

Tâches

Classification de la demande

Consultation du Core Knowledge puis de la Library

Règles de routage de modèles

Modes Automatique, Standard, Premium

Plafonds, repli, arrêt et question à l’utilisateur

Manifeste d’analyse

Livrables

Orchestrateur

Critères d’acceptation

Parcours A de la partie 4

Arrêt propre quand les données sont insuffisantes

Pièges à surveiller

GV-18, GV-19, GV-15

À vérifier avant

V-AR-05 (cadre d’orchestration)

Prompt pour l’IA de code

Implémente l’orchestrateur avec des règles écrites ; demande le cadre retenu avant de coder.

S7.2 — Source Data

Rubrique

Contenu

Objectif

Récupérer et structurer les données avec provenance et millésime.

Pourquoi à ce moment

Données fiables et reproductibles.

Prérequis

S1.7

Références

Guide 5.9 et 6.5

Tâches

Contrat de données : source, identifiant, fréquence, unités, millésime, date de récupération, empreinte

Instantanés des données utilisées

Tables sd_*

Aucune série reconstituée

Livrables

Source Data

Critères d’acceptation

Une analyse peut être rejouée avec les mêmes données

Données datées par date de publication

Pièges à surveiller

T-03, T-04 (AQE)

À vérifier avant

V-LB-04

Prompt pour l’IA de code

Implémente le contrat de données et les instantanés ; ne stocke pas de séries dans l’AKB.

S7.3 — Asset Investigation

Rubrique

Contenu

Objectif

Mener des recherches avec contre-arguments.

Pourquoi à ce moment

Produire des études internes.

Prérequis

S4.7, S7.2

Références

M2 10 ; M4 9

Tâches

Plan de recherche avant la collecte

Recherche contradictoire obligatoire

Dossier de preuves

Propositions de relations et de fiches candidates

Livrables

Investigation

Critères d’acceptation

Parcours C de la partie 4

Pièges à surveiller

LB-21, LB-01

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente l’investigation avec plan, contre-arguments et dossier de preuves.

S7.4 — Validation & Control

Rubrique

Contenu

Objectif

Vérifier et pouvoir bloquer.

Pourquoi à ce moment

Aucune sortie sans contrôle.

Prérequis

S5.2, S2.5

Références

M4 12 ; modules

Tâches

Catalogue central des contrôles

Portes de qualité

Indépendance validateur et producteur

Contrôle de citations et de cohérence

Livrables

Validation

Critères d’acceptation

T-LB-12

T-GV-16

Pièges à surveiller

GV-06, GV-43, KP-05

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente le catalogue de contrôles ; un blocage renvoie un code typé.

S7.5 — Response Engine

Rubrique

Contenu

Objectif

Restituer avec citations, statuts, portée et limites.

Pourquoi à ce moment

Dernière couche vers l’utilisateur.

Prérequis

S7.4, S5.4

Références

M3 9 ; M2 11

Tâches

Gabarits de restitution

Citation obligatoire avec statut et version

Chiffres injectés depuis les enveloppes

Contrôle de concordance texte et résultats

Livrables

Response Engine

Critères d’acceptation

T-KN-13

Aucun chiffre en dehors d’une enveloppe

Pièges à surveiller

KP-35, AP-32, AP-33

À vérifier avant

Aucun

Prompt pour l’IA de code

Implémente la restitution ; les chiffres viennent des enveloppes uniquement.

S7.6 — Registre de schémas et messages

Rubrique

Contenu

Objectif

Fournir tous les messages typés.

Pourquoi à ce moment

Interface stable entre agents.

Prérequis

S1.2

Références

Guide 6.3

Tâches

Catalogue complet des messages

Versions de schéma

Validation systématique

Livrables

Registre

Critères d’acceptation

Tout message invalide est refusé

Pièges à surveiller

GV-14

À vérifier avant

Aucun

Prompt pour l’IA de code

Complète le catalogue de messages de Guide 6.3 et valide chaque échange.

S7.7 — Skills d’exécution

Rubrique

Contenu

Objectif

Créer les procédures répétables des agents.

Pourquoi à ce moment

Réduit les variations de comportement.

Prérequis

S7.3, S7.5

Références

M4 9.4

Tâches

Skills : plan de recherche, ingestion, enregistrement d’étude, proposition de fiche, revue de fiche, lecture de rapport Asset Play, restitution

Registre gov_skills

Version enregistrée à chaque exécution

Livrables

Skills et registre

Critères d’acceptation

T-GV-15

Pièges à surveiller

GV-21, GV-22, GV-23

À vérifier avant

V-GV-01

Prompt pour l’IA de code

Écris des skills courts qui référencent les fiches par clé, sans recopier de connaissance.

Phase 8 — Boucle de prévision

S8.1 — Journal des prévisions

Rubrique

Contenu

Objectif

Enregistrer chaque prévision avant son résultat.

Pourquoi à ce moment

Mesure honnête de la qualité.

Prérequis

S1.4, S7.2

Références

M4 11 ; Guide 6.5

Tâches

Tables gov_forecasts et gov_forecast_outcomes

Horodatage par le serveur

Immuabilité

Baseline obligatoire

Livrables

Journal

Critères d’acceptation

T-GV-08 à T-GV-10

GC-12, GC-13

Pièges à surveiller

GV-05, GV-40, GV-41

À vérifier avant

V-GV-08

Prompt pour l’IA de code

Implémente le journal avec chaînage et refus de modification.

S8.2 — Données observées à l’échéance

Rubrique

Contenu

Objectif

Capter la valeur observée telle qu’elle était disponible.

Pourquoi à ce moment

Éviter le biais rétrospectif.

Prérequis

S8.1

Références

M4 11.3

Tâches

Source de la valeur observée

Date d’observation

Pas de série révisée

Livrables

Collecte à l’échéance

Critères d’acceptation

T-GV-10

Pièges à surveiller

GV-39

À vérifier avant

V-GV-09

Prompt pour l’IA de code

Demande la source des données observées pour Bitcoin avant de coder.

S8.3 — Évaluation par l’AQE

Rubrique

Contenu

Objectif

Mesurer erreurs et apport par rapport à la référence.

Pourquoi à ce moment

Seule l’évaluation compte.

Prérequis

S8.2, S2.5

Références

AQE F12.6, F19.4

Tâches

Métriques d’erreur et score relatif à la baseline

Couverture des intervalles

Enveloppes rattachées au résultat

Livrables

Évaluation

Critères d’acceptation

Comparaison à la référence calculée

Mêmes horizon et période pour comparer des modèles

Pièges à surveiller

GV-42

À vérifier avant

Aucun

Prompt pour l’IA de code

Évalue chaque prévision avec les métriques de F12.6 et la référence simple.

S8.4 — Premier cas : Bitcoin à 24 heures

Rubrique

Contenu

Objectif

Faire tourner la boucle complète.

Pourquoi à ce moment

Premier cas d’usage décidé.

Prérequis

S8.3

Références

M4 11 ; AQE F12, F6

Tâches

Définir la variable prédite (valeur, intervalle ou probabilité)

Choisir référence et méthodes

Programmer prévision, observation, évaluation

Journaliser

Livrables

Boucle Bitcoin

Critères d’acceptation

Parcours E de la partie 4

Toute prévision évaluée à l’échéance

Pièges à surveiller

GV-40, GV-41

À vérifier avant

V-GV-08

Prompt pour l’IA de code

Fais tourner la boucle sur Bitcoin à 24 heures ; la variable prédite doit être définie avant le premier calcul.

Phase 9 — Premier produit Research

S9.1 — Thème et public

Rubrique

Contenu

Objectif

Choisir un sujet précis avec un besoin réel.

Pourquoi à ce moment

Éviter un produit universel.

Prérequis

Phases 4 à 7

Références

Réponses 14 et 33

Tâches

Choisir parmi veille sectorielle, macroéconomie, analyse d’entreprise, rapport thématique

Définir la question, le public, la forme

Livrables

Fiche produit

Critères d’acceptation

Une question précise ; un client potentiel identifié

Pièges à surveiller

A-08 (AQE)

À vérifier avant

V-LB-11, V-KN-07

Prompt pour l’IA de code

Aide à formaliser la fiche produit ; ne la décide pas.

S9.2 — Corpus et fiches nécessaires

Rubrique

Contenu

Objectif

Préparer sources, fiches et méthodes du thème.

Pourquoi à ce moment

Les rapports s’appuient sur du contenu validé.

Prérequis

S9.1

Références

M2 3.4 ; M3 11.3

Tâches

Compléter le corpus

Valider les fiches nécessaires

Vérifier les paramètres datés

Livrables

Corpus et fiches

Critères d’acceptation

Fiches critiques validées

Pièges à surveiller

KP-06

À vérifier avant

Aucun

Prompt pour l’IA de code

Liste ce qui manque pour le thème ; ne complète rien sans validation.

S9.3 — Production de bout en bout

Rubrique

Contenu

Objectif

Produire le rapport par le parcours C.

Pourquoi à ce moment

Test réel du système.

Prérequis

S9.2, S7.1 à S7.7

Références

Guide partie 4, parcours C

Tâches

Lancer le parcours C

Suivre manifestes et exécutions

Contrôler les citations

Livrables

Rapport brouillon

Critères d’acceptation

Aucun chiffre en dehors d’une enveloppe

Toute citation résolue

Pièges à surveiller

LB-01, KP-35

À vérifier avant

Aucun

Prompt pour l’IA de code

Exécute le parcours C et rapporte chaque anomalie.

S9.4 — Revue humaine

Rubrique

Contenu

Objectif

Faire relire le rapport et ses connaissances candidates.

Pourquoi à ce moment

Validation humaine décidée.

Prérequis

S9.3

Références

M3 5

Tâches

Relecture du rapport

Revue des fiches candidates

Consignation des corrections

Livrables

Rapport relu

Critères d’acceptation

Décisions journalisées

Pièges à surveiller

KP-04, KP-28

À vérifier avant

Aucun

Prompt pour l’IA de code

Prépare le dossier de revue ; l’humain décide.

S9.5 — Livraison et capitalisation

Rubrique

Contenu

Objectif

Publier, archiver, proposer les connaissances.

Pourquoi à ce moment

Boucle d’apprentissage.

Prérequis

S9.4

Références

M2 10 ; M3 6

Tâches

Version publiée immuable

Archivage

Fiches proposées

Retour d’expérience

Livrables

Rapport publié

Critères d’acceptation

Manifeste complet ; rapport rejouable

Pièges à surveiller

GV-15

À vérifier avant

Aucun

Prompt pour l’IA de code

Archive le rapport et propose les fiches ; ne les valide pas.

Phase 10 — Durcissement et évaluation

S10.1 — Revue de sécurité

Rubrique

Contenu

Objectif

Vérifier droits, secrets, injections, garde externe.

Pourquoi à ce moment

Avant tout usage réel.

Prérequis

Phases 1 à 7

Références

M4 10 ; Guide 7.2

Tâches

Revue des politiques de lignes

Analyse de secrets

Tests d’injection d’instructions

Test de la garde d’appels externes

Livrables

Rapport de sécurité

Critères d’acceptation

Aucun accès non autorisé

T-LB-08

Pièges à surveiller

GV-03, GV-04, GV-24

À vérifier avant

Aucun

Prompt pour l’IA de code

Réalise la revue de la liste de Guide 7.2 et rapporte chaque écart.

S10.2 — Sauvegardes et restauration

Rubrique

Contenu

Objectif

Garantir qu’on peut restaurer.

Pourquoi à ce moment

Un jour ils seront nécessaires.

Prérequis

S1.1

Références

M4 10.7

Tâches

Politique de sauvegarde

Test de restauration

Livrables

Procédure

Critères d’acceptation

Restauration réussie

Pièges à surveiller

GV-31

À vérifier avant

V-GV-03

Prompt pour l’IA de code

Documente et teste la restauration.

S10.3 — Coûts, plafonds et alertes

Rubrique

Contenu

Objectif

Piloter les dépenses.

Pourquoi à ce moment

Les modèles et API ont des coûts réels.

Prérequis

S1.6

Références

M4 4 ; réponse 30

Tâches

Tableau de coûts par tâche et par modèle

Plafonds et règles de repli

Alertes

Livrables

Suivi de coûts

Critères d’acceptation

Dépassement détecté

Pièges à surveiller

GV-19

À vérifier avant

Aucun

Prompt pour l’IA de code

Construis le suivi de coûts à partir de gov_runs.

S10.4 — Évaluation Standard et Premium

Rubrique

Contenu

Objectif

Mesurer l’apport réel du Premium.

Pourquoi à ce moment

Les gains annoncés sont des hypothèses.

Prérequis

S9.3

Références

Guide 7.5

Tâches

Produire cinq rapports types dans les deux modes

Appliquer la grille d’évaluation

Mesurer le coût réel

Livrables

Rapport d’évaluation

Critères d’acceptation

Grille remplie ; coût par tâche réussie

Pièges à surveiller

GV-42

À vérifier avant

Aucun

Prompt pour l’IA de code

Prépare le protocole ; ne conclus pas avant d’avoir les mesures.

S10.5 — Reproductibilité

Rubrique

Contenu

Objectif

Rejouer une analyse à partir de son manifeste.

Pourquoi à ce moment

Condition de la confiance.

Prérequis

S7.1

Références

M4 3.5

Tâches

Rejouer un manifeste

Comparer les résultats

Livrables

Test

Critères d’acceptation

T-GV-07

Pièges à surveiller

GV-15, GV-16

À vérifier avant

Aucun

Prompt pour l’IA de code

Écris et exécute le test de rejeu.

S10.6 — Revue des spécifications

Rubrique

Contenu

Objectif

Mettre les spécifications en accord avec le code.

Pourquoi à ce moment

La documentation dérive.

Prérequis

Toutes

Références

Guide 8

Tâches

Relire chaque spécification

Corriger les écarts

Clore les points « À vérifier »

Livrables

Spécifications à jour

Critères d’acceptation

Aucun écart non traité

Pièges à surveiller

GV-25, GV-26

À vérifier avant

Tous les V-

Prompt pour l’IA de code

Compare code et spécifications et liste les écarts.

Phase 11 — Extensions hors V1

Extension

Condition préalable

Remarque

Offre Intelligence (suivi dans le temps)

Première offre Research stable ; surveillance et alertes

Exécutions planifiées, détection de dérive

Offre Quant (calculs, modélisation, simulation)

Chaque méthode appelable seule avec son enveloppe

Tests de robustesse suffisants

Offre Enterprise

Séparation entre clients, sécurité, droits, souveraineté

Hors V1

Sources payantes

Valeur mesurable démontrée

Conditions contractuelles

SSRN et NBER en texte intégral

Autorisation des titulaires

Références seulement en V1

Autres langues

Besoin avéré

Architecture déjà prête

Apprentissage par renforcement et modèles de fondation

Évaluation sur tâches réelles

Exploratoire

Offre publique pour particuliers

Réutilisation d’une partie de l’infrastructure

Statut réglementaire à valider
