Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 2 — Infrastructure, dépôt et conventions

Partie 2 — Infrastructure, dépôt et conventions

2.1 Choix techniques

La pile technique n’est pas arrêtée. Le tableau donne une recommandation et son motif pour chaque choix : ils sont à décider avant la phase 1 (ADR, partie 8.3). L’IA de code ne les tranche pas seule.

Choix

Recommandation

Motif

Statut

Langage et service de l’AQE

Python, en service séparé exposé par une API interne

Bibliothèques de calcul scientifique, tests différentiels contre des outils de référence ; les fonctions serverless de Supabase ne conviennent pas à des calculs lourds (limites à vérifier)

À décider

Langage de l’orchestrateur et des agents

Le même que l’AQE pour limiter les langages à maintenir par une seule personne

Maintenance d’un projet mené en solo

À décider

Base de données

Supabase Postgres, avec pgvector

Envisagé par le porteur du projet

Décidé (plan à vérifier)

Stockage de fichiers

Supabase Storage (1 Go au total, 50 Mo par fichier sur le plan gratuit)

Vérifié en ligne le 30 octobre 2026

Décidé (limites à revérifier)

Tâches planifiées

Planificateur de la base ou d’un serveur

Moissonnage, revalidation, vérification de chaîne ; options à comparer

À décider

Envoi d’e-mail

Celui du rapport hebdomadaire existant

Déjà en place

À vérifier

Déploiement du service AQE

Conteneur sur un hébergeur à choisir

Aucune contrainte de budget pour concevoir

À décider

Contrats de données

JSON Schema (draft 2020-12) pour l’enveloppe et les messages

Validation automatique ; lisible par un humain (réponse 25)

Proposé

Tests

Cadre standard du langage choisi, plus tests de contrat sur les schémas

Voir 2.5

Proposé

Intégration continue

À choisir selon l’hébergeur du dépôt

Les tests doivent bloquer toute fusion

À décider

2.2 Arborescence du dépôt proposée

Les noms sont indicatifs. L’IA de code adapte à l’existant après l’audit (étape S0.1) et ne déplace jamais le code d’Asset Play sans décision.

asset-ia/

  AGENTS.md                      invariants courts (partie 9)

  docs/

    specs/                       copies Markdown du guide, de l'AQE, des modules 1 à 4

    decisions/                   ADR : une décision par fichier

  contracts/                     JSON Schema : enveloppe, messages, codes d'erreur

  akb/

    migrations/                  SQL versionné (gov_, ap_, ar_, ck_, aqe_, sd_)

    modules/

      governance/  asset_play_reports/  research_library/  core_knowledge/

    adapters/                    sources externes : un adaptateur par source

  aqe/

    registry/                    registre des méthodes (fiche -> code -> tests)

    router/                      routage déterministe, préconditions

    envelope/                    construction de l'enveloppe de résultat

    families/                    f01_math_financiere/ ... f20_optimisation/

    tests/                       golden/  property/  differential/  regression/

  agents/

    orchestrator/  source_data/  investigation/  validation/  response/

    gateway/                     passerelle unique d'appel de modèles

    skills/                      un dossier par skill (SKILL.md)

  infra/                         configuration, tâches planifiées, alertes

  tests/e2e/                     parcours de bout en bout (partie 4)

  scripts/                       outils de maintenance

2.3 Environnements et secrets

Variable (nom proposé)

Usage

Règle

SUPABASE_URL, SUPABASE_SERVICE_KEY

Accès serveur à la base de l’AKB

Clé de service uniquement côté serveur ; jamais dans une application cliente

SUPABASE_ANON_KEY

Accès limité par les politiques de lignes

Peut être exposée si les politiques sont correctes

MISTRAL_API_KEY

Embeddings, OCR, modèles Mistral

Appels via la passerelle seulement

ANTHROPIC_API_KEY

Modèles Claude

Appels via la passerelle seulement

OPENALEX_API_KEY

Catalogue scientifique (clé gratuite obligatoire)

Budget quotidien surveillé

CROSSREF_MAILTO

Adresse pour le « polite pool » de Crossref

Une adresse réelle

FRED_API_KEY, MARKETAUX_API_KEY

Séries économiques, actualités

Déjà utilisées par Asset Play (à vérifier)

EMAIL_PROVIDER_KEY

Envoi du rapport du dimanche

Existant (à vérifier)

APP_ENV

dev, test, prod

Les clés de prod ne sont jamais présentes en dev

Le fichier d’exemple d’environnement contient les noms, jamais les valeurs ; le vrai fichier est ignoré par le contrôle de version.

Une analyse automatique de secrets s’exécute à chaque modification (GV-08).

Deux projets distincts au minimum : développement et production ; jamais de données de joueurs en développement.

2.4 Conventions de données

Sujet

Règle

Référence

Identifiants

Préfixes par module (apc-, aps-, apr-, doc-, int-, ck., run-, man-, fc-, skill.) ; uniques ; stables ; jamais réutilisés

Module 4, 3.1

Dates et heures

ISO 8601 en UTC en base ; heure de Paris à l’affichage ; trois dates pour un document (publication, version, collecte)

Modules 2 et 4

Fuseaux et calendriers

Calendriers versionnés par place ; jours calendaires de Paris pour Asset Play

AQE F1.1

Langues

Français et anglais ; langue d’origine conservée ; traductions étiquetées

Module 2

Nombres et unités

Unité obligatoire pour toute grandeur ; décimal pour les montants ; jamais de flottant pour la monnaie

AQE F19.13

Annualisation

Table de décision unique par classe d’actifs (252 actions, 365 crypto) définie en F1.1

AQE audit n° 19

JSON

Clés en snake_case ; versions de schéma explicites (schema_version)

Partie 6

Versions

Version majeure si le sens change, mineure si la forme change

Module 3, KP-18

Statuts

Vocabulaires fermés ; jamais réinterprétés d’un module à l’autre

Module 4, GV-14

Noms de tables

Préfixes : gov_, ap_, ar_, ck_, aqe_, sd_

Partie 6.5

Clés de connaissance

ck.<domaine>.<sujet> en minuscules ASCII

Module 3

Codes d’erreur

INPUT_INVALID, PRECONDITION_FAILED, INSUFFICIENT_DATA, NON_CONVERGENCE, OUT_OF_DOMAIN, AMBIGUOUS_INPUT

AQE A.6 ; partie 6.4

Encodage

UTF-8 partout ; normalisation Unicode des clés

—

Arrondis

À la fin du calcul seulement ; règle légale par juridiction

AQE C-08

2.5 Stratégie de tests

Type

Ce qu’il vérifie

Où

Quand

Tests de référence (golden)

Un calcul ou une extraction contre un cas de la littérature ou un cas manuel

aqe/tests/golden ; fixtures des modules

À chaque modification

Tests de propriétés

Monotonie, homogénéité, invariance d’échelle et d’unité, cas limites (par exemple Gordon quand g tend vers 0)

aqe/tests/property

À chaque modification

Tests différentiels

Deux implémentations indépendantes ou un outil de référence donnent le même résultat

aqe/tests/differential

À chaque modification

Tests de non-régression

Un changement de version ne modifie pas des résultats anciens sans décision

aqe/tests/regression

À chaque version

Tests de contrat

Les messages et enveloppes respectent le JSON Schema

contracts et tests

À chaque modification

Tests d’intégration

Deux composants ensemble (par exemple ingestion et index)

tests de chaque module

À chaque modification

Tests de bout en bout

Les parcours de la partie 4

tests/e2e

Avant chaque phase terminée

Tests de sécurité

Politiques de lignes, garde d’appels externes, injection d’instructions

tests de chaque module

À chaque modification de droits

Évaluation de qualité

Rappel de la recherche sur un jeu de questions ; qualité des prévisions

jeux de référence

À chaque changement de modèle ou d’index

Le rapport AAI v3 est le premier jeu de référence du module 1.

Un test qui échoue bloque la fusion ; un test qu’on ne sait pas écrire est une alerte sur la spécification.

Les cas de référence servent aussi de preuve de reproductibilité pour les fiches de méthodes du Core Knowledge.

2.6 Journalisation et observabilité

Journaux structurés en JSON, avec task_id, run_id, composant, niveau et horodatage UTC.

Aucun secret et aucune donnée de joueur dans les journaux ; seulement des références d’objets.

Le journal d’événements du module 4 est distinct des journaux techniques : il est append-only et chaîné.

Chaque tâche planifiée écrit un battement ; l’absence de battement déclenche une alerte.

Un tableau de suivi minimal : coûts par tâche et modèle, erreurs par code, retard d’index, état des sources, occupation de la base.

2.7 Migrations et politiques d’accès

Une migration par changement ; une migration déjà appliquée n’est jamais modifiée.

Chaque table est créée avec son contrôle de lignes (RLS) activé et au moins une politique ; une table sans politique est refusée par un test.

Les valeurs de vocabulaire fermé sont des contraintes de base (CHECK) ; ajouter une valeur est une migration.

Les jeux de données d’amorçage sont des fichiers versionnés, jamais des manipulations manuelles.

Une migration touchant le journal d’événements doit préserver la chaîne d’empreintes (GV-38).

2.8 Git, revue et décisions

Branches courtes, une par étape ; messages de commit au format « étape : action ».

Chaque demande de fusion cite l’étape, les tests ajoutés et les pièges traités.

Chaque décision d’architecture est un fichier dans docs/decisions (contexte, options, décision, conséquences).

Les spécifications Markdown sont mises à jour dans la même fusion que le code qui les change.

Une fusion qui change une instruction, un skill ou un schéma de contrat suit le chemin d’un changement de code : revue et tests.

2.9 Passerelle de modèles

Tout appel à un modèle, à un embedding ou à un OCR passe par un seul module. C’est ce qui permet d’appliquer les règles de coût, de classe de données, de version et de journal sans dépendre du bon vouloir de chaque agent.

N°

Étape de la passerelle

Détail

Piège couvert

1

Réception

task_id, composant, alias du modèle, entrées (références d’objets), schéma de sortie attendu, skill_id et version

GV-18, GV-20

2

Garde de classe de données

Lit la classe de chaque entrée ; bloque si elle dépasse l’autorisation du fournisseur

GV-04

3

Résolution de l’alias

Alias de rôle (par exemple « extraction », « analyse ») vers un identifiant de modèle lu dans une configuration versionnée

Rapport d’architecture

4

Appel

Paramètres déterministes pour l’extraction ; délai maximal ; nombre de tentatives borné

Reproductibilité

5

Validation de la sortie

JSON Schema ; sortie invalide : nouvelle tentative puis escalade selon les règles ; jamais de réparation silencieuse

KP-03, LB-10

6

Enregistrement de l’exécution

Modèle, version, jetons, coût, entrées et sorties par référence, statut, code d’erreur

GV-19

7

Plafonds

Contrôle de budget par tâche et alerte ; règle de repli définie

Réponse 30

8

Retour

Sortie validée et run_id

—
