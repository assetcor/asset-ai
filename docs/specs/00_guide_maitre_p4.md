Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 4 — Parcours de bout en bout

Partie 4 — Parcours de bout en bout

Ces parcours montrent comment les composants travaillent ensemble. Ils servent de tests de bout en bout (tests/e2e) et de preuve que la spécification est complète : si une étape d’un parcours n’a pas de composant, d’objet ou de contrôle, il manque quelque chose dans la conception.

Parcours A — Question simple sur un concept

Exemple : « Que mesure l’élasticité-prix de la demande ? »

N°

Composant

Action

Objets créés ou lus

Contrôles

Si échec

1

Interface

Reçoit la question et crée la tâche

task_id

Entrée non vide

INPUT_INVALID

2

Orchestrateur

Classe la demande par la passerelle (modèle économique) ; mode Automatique

run_id

Exécution enregistrée

Question de précision à l’utilisateur

3

Orchestrateur

Demande la fiche par clé : knowledge.get(ck.demande.elasticite_prix)

Fiche Validated v1.0 lue ; événement de lecture

Statut Validated ou Contested ; version épinglée

Fiche absente : étape 4b

4

Orchestrateur

La connaissance suffit : aucune recherche plus large

Décision journalisée

—

4b : recherche dans la Library, puis réponse « connaissance non disponible » avec périmètre couvert

5

Response Engine

Compose la réponse : définition, formule, limites, statut, version, portée

run_id de restitution

Citation obligatoire avec statut

Une Candidate n’est jamais présentée comme un fait

6

Validation & Control

Vérifie que la clé et la version citées existent et que le statut est affiché

Résultat de contrôle

CK de citation

Blocage de la réponse

7

Module 4

Enregistre le manifeste de la tâche (fiche, version, modèles)

man-…

Références complètes

—

8

Interface

Affiche la réponse

—

—

—

Parcours B — Calcul quantitatif demandé

Exemple : « Estime l’élasticité-prix de la demande d’un produit à partir de ces données. »

N°

Composant

Action

Objets créés ou lus

Contrôles

Si échec

1

Orchestrateur

Classe la tâche : estimation d’élasticité ; demande la fiche de méthode

Fiche K03 lue

Fiche présente

Investigation si la méthode est inconnue

2

Source Data

Récupère ou référence le jeu de données avec millésime et empreinte

Jeu de données et instantané

Date de disponibilité, unités, devise

INSUFFICIENT_DATA ou AMBIGUOUS_INPUT

3

AQE — routeur

Applique l’arbre de sélection : variation exogène, sinon instrument valide, sinon panel, sinon « non identifié »

Méthodes candidates et écartées avec raisons

Préconditions du registre (force de l’instrument, endogénéité)

PRECONDITION_FAILED avec alternative

4

AQE — méthode

Exécute la méthode choisie

Enveloppe de résultat

Signe et plage plausibles ; stabilité

NON_CONVERGENCE ou OUT_OF_DOMAIN

5

AQE

Remplit l’enveloppe : method_id, version, knowledge_ref, inputs_used, assumptions, checks, warnings, robustness, confidence_status

Enveloppe complète

Schéma de l’enveloppe

Rejet de l’enveloppe

6

Module 4

Enregistre l’exécution et le manifeste

run_id, man-…

Références avec versions

—

7

Validation & Control

Vérifie unités, cohérence, correspondance entre résultats et conclusions

Résultat de contrôle

Contrôles de portes

Correction ou arrêt

8

Investigation (option)

Enregistre une étude interne avec dossier de preuves

int-…

Enveloppe jointe (KC et CK-LB-11)

Refus sans enveloppe

9

Response Engine

Restitue avec les chiffres de l’enveloppe, la méthode, les limites et la mention « non identifié » le cas échéant

Rendu

Chiffres issus de l’enveloppe seulement

Blocage si un chiffre n’est pas dans l’enveloppe

Parcours C — Rapport Research complet

Exemple : « Rapport sur l’effet d’une hausse des taux directeurs sur l’investissement des entreprises d’un secteur. » Mode Premium.

N°

Composant

Action

Objets créés ou lus

Contrôles

Si échec

1

Interface et orchestrateur

Cadre la question, le public, la forme, le niveau de qualité ; crée la tâche

task_id, fiche produit

Question précise

Question de précision

2

Orchestrateur

Évalue la couverture : Core Knowledge puis Library

Taux de couverture, dernière mise à jour

Périmètre couvert noté

Recherche externe

3

Investigation

Écrit le plan de recherche : sources, termes, critères d’inclusion, recherche contradictoire

Plan daté

Plan enregistré avant la collecte

Plan refusé s’il n’a pas de volet contradictoire

4

Adaptateurs et Library

Découverte et ingestion : identification, dédoublonnage, licence, extraction, passages, index

doc-…, versions, passages

Classe de licence ; trois dates

Document écarté et journalisé

5

Investigation

Lit passages et tableaux ; relève niveaux de source et statut d’évaluation

Liste de passages utilisés

Citation retrouvable

Passage non retrouvé : retiré

6

Source Data

Récupère séries et millésimes utiles

Jeux de données et instantanés

Point-in-time

INSUFFICIENT_DATA

7

AQE

Calculs : qualification des séries, relations, comparaison de méthodes

Enveloppes de résultat

Préconditions ; pièges de la famille

Refus typé avec alternative

8

Investigation

Contre-arguments : cherche les travaux contradictoires ; propose relations et divergences

Relations proposées, divergences

Au moins une recherche contradictoire

Rapport bloqué sans volet contradictoire

9

Library

Enregistre l’étude interne avec son dossier de preuves ; statut terminée

int-…

Enveloppes jointes ; reproductibilité

Étude refusée

10

Validation & Control

Contrôle citations, dates, unités, cohérence, indépendance

Résultats de contrôle

Toutes les portes

Retour à l’étape concernée

11

Response Engine

Rédige avec citations, statuts, portée, limites, divergences

Rendu

Chiffres des enveloppes ; statut affiché

Blocage

12

Humain

Relit le rapport

Décision de revue

Validation humaine

Corrections

13

Module 4

Publie la version immuable ; manifeste complet ; événement

Version publiée, man-…

Empreinte ; chaîne du journal

Refus de publication

14

Core Knowledge

Propose des fiches candidates (résultats, synthèse) avec portée et limites

ck.…, Candidate

Contrôles automatiques

Fiche rejetée avec motif

Parcours D — Rapport hebdomadaire d’Asset Play

N°

Composant

Action

Objets créés ou lus

Contrôles

Si échec

1

Planificateur

Déclenche la production le dimanche

Battement de tâche

Tâche exécutée dans le délai

Alerte d’absence de battement

2

Asset Play

Prend la copie figée à heure fixe

apc-…

Horodatage ; comptes ; exclusions

Arrêt et alerte

3

Asset Play

Calcule les études (décisions, temps, population, lots, durées, instantané, cours, groupes)

aps-…

Unités séparées ; exclusions nommées

Étude manquante signalée

4

Asset Play

Contrôle de réconciliation

check_id

Écarts à zéro ou expliqués

Rapport marqué à risque

5

Asset Play

Attribue le niveau de preuve à chaque résultat

18 lignes qualifiées

Niveau, unité, effectif, lecture interdite

Résultat Non établi avec cause

6

Asset Play

Assemble le JSON du rapport (12 parties)

JSON

Schéma du rapport

Rapport refusé

7

AKB — Module 1

Contrôles d’entrée : invariants de somme, seuil de 30 sujets, référence, heure de la copie

Résultat de contrôle

CK-01 à CK-12

Blocage avant envoi (si décidé) et alerte

8

Asset Play

Rend le message (HTML avec texte alternatif)

Rendu

Concordance texte et JSON

Rapport non envoyé

9

Asset Play

Envoie l’e-mail

delivery

Statut d’envoi

Nouvelle tentative ; alerte

10

AKB — Module 1

Archive le JSON et le rendu, avec empreinte et liens

apr-…

Idempotence ; immuabilité

Doublon ignoré

11

Module 4

Enregistre l’objet, les relations, l’événement ; indexe

Registre, journal, index

GC-01 à GC-03

Réconciliation signale

12

AKB — Module 1

Compare avec le rapport de référence publié ; calcule l’éligibilité à la promotion

Comparaison

Même protocole ; référence explicite

Comparaison refusée ou signalée

Parcours E — Prévision Bitcoin à 24 heures

N°

Composant

Action

Objets créés ou lus

Contrôles

Si échec

1

Planificateur

Déclenche la boucle à heure fixe

Battement

—

Alerte

2

Source Data

Collecte prix, volatilité et indicateurs disponibles à cette heure

Instantané

Date de disponibilité

INSUFFICIENT_DATA : absence enregistrée

3

Module 4

Crée le manifeste des données et des méthodes

man-…

Références complètes

—

4

AQE

Calcule la prévision et la référence simple

Enveloppes

Variable prédite définie ; baseline

Prévision refusée sans baseline

5

Module 4

Enregistre dans le journal avec horodatage serveur et empreinte chaînée

fc-…

Immuabilité ; due_at après made_at

Refus

6

Planificateur

Attend l’échéance

—

—

—

7

Source Data

Récupère la valeur observée telle qu’elle était disponible

Observation

Date d’observation après l’échéance

Observation refusée

8

AQE

Évalue : erreur, comparaison à la référence, couverture de l’intervalle

Enveloppe d’évaluation

Mêmes horizon et période

—

9

Module 4

Enregistre le résultat de l’évaluation

Résultat lié à fc-…

Chaînage

—

10

AQE

Agrège périodiquement : comparaison de méthodes sur les mêmes périodes

Rapport d’évaluation

Pas de conclusion sans effectif suffisant

INSUFFICIENT_DATA

11

Investigation et humain

Analysent les écarts et proposent des enseignements

Hypothèses, observations

Aucune hypothèse présentée comme un fait

—

Parcours F — Incidents et événements automatiques

Événement

Détection

Effet automatique

Action humaine

Objets touchés

Un article utilisé est rétracté

Surveillance Crossref ou arXiv

Document marqué ; fiches et études utilisatrices en revue

Décider du statut des fiches

Document, études, fiches

Une constante réglementaire atteint son expiration

Calendrier de revalidation

Fiche K08 en revue ; calculs dépendants signalés

Relire la source primaire

Fiche K08, enveloppes récentes

Une formule ou définition est modifiée

Version de fiche

Fiches dépendantes marquées à revoir ; tests partagés relancés

Valider ou corriger

Fiches, méthodes AQE

Une API change ses limites ou son format

Test de santé, erreurs de format

Source en dégradé ; alerte

Relire les conditions ; ajuster l’adaptateur

Source, adaptateur

Une tâche planifiée s’arrête

Absence de battement

Alerte

Diagnostiquer

Tâche, journal

Le journal d’événements est altéré

Vérification quotidienne de chaîne

Alerte critique

Enquête, restauration

Journal

Un appel externe avec donnée non autorisée

Garde d’appels externes

Appel bloqué et journalisé

Corriger la tâche appelante

Exécution, journal

Le plafond de coût d’une tâche est atteint

Passerelle de modèles

Règle de repli ; alerte

Décider de poursuivre

Exécutions
