Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 5 — Intégration AQE ↔ AKB

Partie 5 — Intégration AQE ↔ AKB

5.1 Principe

Une seule source de vérité par méthode

L’AKB documente : définition, conditions d’usage, limites, alternatives, cas de référence, constantes datées, preuves.

L’AQE exécute : routage déterministe, calcul, enveloppe, tests.

Les deux se relient par une clé de fiche et un identifiant de méthode, avec leurs versions.

L’état d’implémentation d’une méthode (spécifié, implémenté, vérifié) reste dans l’AQE ; ce n’est pas le statut de connaissance.

Question

AQE

AKB

Qui sait comment faire le calcul ?

Code et tests

Fiche (documentation)

Qui exécute le calcul ?

Oui

Non

Qui conserve les résultats et leur contexte ?

Enveloppe de résultat

Études internes, rapports, journal d’exécutions

Qui garde les constantes et seuils datés ?

Les lit au moment du calcul

Fiches K08

Qui décide qu’une méthode est applicable ?

Préconditions déterministes

Conditions d’usage documentées

Qui valide une connaissance ?

Aucun

Humain, via le Core Knowledge

Qui enregistre une prévision ?

La calcule

Journal des prévisions (module 4)

5.2 Correspondance des identifiants

Côté AQE

Côté AKB

Remarque

method_id (par exemple F13.2 ou val.dcf.fcff)

canonical_key de la fiche (ck.demande.elasticite_prix)

Table aqe_methods : method_id, ck_key, version AQE, version de fiche, statut d’implémentation

Version de méthode (majeure et mineure)

version_label de la fiche

Une version majeure change le sens ; elle exige une nouvelle revue de la fiche

Cas de référence (golden tests)

type_payload.golden_tests de la fiche

Mêmes fichiers dans le dépôt, référencés par empreinte

Pièges et usages interdits

Fiches K05 et champ limits

Un piège devient une précondition ou un avertissement dans l’AQE

Constantes et seuils

Fiches K08

Lecture par clé avec date de référence

Enveloppe de résultat

Objets des études et rapports

run_id et manifest_id relient les deux

5.3 Enveloppe étendue

Champ

Contenu

Origine

result

Valeur(s) avec unité

AQE

method_id, method_version

Méthode et version exécutées

AQE

knowledge_ref

Clé et version de la fiche, statut au moment du calcul

AKB

inputs_used

Objets lus : identifiant, version, empreinte, source, date de disponibilité

Source Data, AKB

parameters_used

Fiches K08 utilisées : clé, version, valeur, date d’effet

AKB

assumptions

Hypothèses retenues, vérifiées ou non

AQE

checks, warnings, limitations

Contrôles et avertissements (dont ceux issus des fiches K05)

AQE, AKB

alternatives

Méthodes écartées avec la raison

AQE

trace

Sous-calculs intermédiaires

AQE

robustness, confidence_status

Sensibilités, stabilité, accord entre méthodes ; statut discret avec composantes

AQE F19.11

run_id, manifest_id, task_id

Liens vers le registre d’exécutions et le manifeste

Module 4

data_class

Classe de données des entrées

Module 4

error

Code typé, cause, alternative éventuelle (en cas d’échec)

AQE

5.4 Flux d’un calcul

N°

Étape

Détail

1

Demande

aqe.compute.request avec task_id, question, objets de données, mode

2

Qualification

Le routeur classe la question et retient les familles candidates

3

Lecture des fiches

Pour chaque méthode candidate : knowledge.get de sa fiche ; conditions d’usage et limites

4

Inventaire des données

Comparaison des entrées requises à celles disponibles, avec millésime

5

Filtrage

Préconditions du registre ; méthodes écartées avec la raison

6

Paramètres datés

Lecture des fiches K08 à la date de référence

7

Exécution

Calcul ; enregistrement de l’exécution (gov.run.start et finish)

8

Contrôles

Cohérence de sortie ; avertissements des fiches K05

9

Enveloppe

Construction de l’enveloppe étendue ; statut de confiance

10

Archivage

Le résultat est rattaché à une étude interne ou à un rapport ; manifeste mis à jour

11

Validation

Validation & Control vérifie ; blocage possible

12

Restitution

Response Engine reprend les chiffres de l’enveloppe

5.5 Constantes et paramètres datés

Une constante (seuil réglementaire, paramètre de marché, convention) vit dans une fiche K08 avec juridiction, date d’effet, date d’expiration et source primaire.

L’AQE ne code aucune constante réglementaire en dur : il la lit par clé avec une date de référence.

Une constante expirée ou contestée : refus (OUT_OF_DOMAIN) pour les paramètres critiques, avertissement pour les autres, selon la criticité de la fiche.

L’enveloppe enregistre la version de chaque paramètre utilisé, pour que le calcul soit rejouable.

Les constantes marquées « à sourcer » dans le catalogue AQE sont importées en Candidate ; aucune n’est utilisée comme valide avant sa revue.

5.6 Pièges et limites vers avertissements

Source dans l’AKB

Effet dans l’AQE

Champ « Quand ne pas l’utiliser » d’une fiche K03

Précondition bloquante ou avertissement selon la gravité

Fiche K05 liée à la méthode

Texte repris dans warnings avec sa clé

Hypothèses testables de la fiche

Tests du registre de préconditions

Alternatives de la fiche

Méthodes proposées dans alternatives de l’enveloppe

Limites et incertitudes

Reprises dans limitations

5.7 Statuts à l’exécution

Décision à prendre (V-AR-06) : l’AQE exécute-t-il une méthode dont la fiche n’est pas Validated ?

Option

Description

Avantages

Limites

A — Stricte

Exécution seulement si la fiche est Validated

Garantie maximale

Bloque tout tant que la validation humaine n’est pas faite

B — Marquée (recommandée en V1)

Exécution possible si la méthode est implémentée et vérifiée ; l’enveloppe porte le statut de la fiche et un avertissement « fiche non validée »

Permet d’avancer ; transparent

Demande une restitution rigoureuse des avertissements

Exception

Pour les paramètres critiques (K08), la règle stricte s’applique toujours

Évite des constantes périmées

—

5.8 Propagation des changements

Événement

Effet

Une fiche change de version

La table de correspondance est mise à jour ; les tests de référence sont relancés ; les fiches dépendantes sont mises en revue

Une méthode AQE change de version

La concordance avec la fiche est vérifiée ; une version majeure ouvre une revue de la fiche

Une fiche passe en Contested ou Deprecated

Les nouveaux calculs portent un avertissement ; les anciens restent rejouables par leur version épinglée

Une constante change

Une nouvelle version de fiche est publiée ; les calculs ultérieurs l’utilisent ; les enveloppes anciennes ne sont pas modifiées

Un test de référence échoue

L’implémentation est marquée non vérifiée ; la fiche est mise en revue

5.9 Source Data : contrat de données

Source Data n’est pas un module de l’AKB. Il fournit à l’AQE et aux agents des données avec leur provenance. Spécification minimale proposée :

Champ

Contenu

Règle

dataset_ref

Fournisseur, identifiant de série, fréquence, unités, devise

Jamais de série sans unité

as_of

Date de disponibilité de la donnée (millésime)

Point-in-time : pas de donnée révisée pour simuler le passé

retrieved_at

Date de récupération

UTC

hash

Empreinte du contenu récupéré

Détecte toute modification

snapshot_ref

Instantané stocké des données utilisées par une analyse

Nécessaire pour rejouer

source_id

Référence au registre des sources

Conditions et licence

quality

Valeurs manquantes, ruptures, traitements

Aucun comblement silencieux

Les séries brutes vivent dans Source Data (tables sd_*), pas dans l’AKB ; l’AKB garde la référence et l’empreinte.

Une analyse peut être rejouée si l’instantané est conservé ; sinon la reproductibilité est limitée et signalée.

Décision à prendre : durée de conservation des instantanés et espace de stockage associé.

5.10 Migration des calculs du rapport Asset Play et comportement des investisseurs

Les calculs du rapport hebdomadaire ont presque tous une famille AQE d’accueil (module 1, section 9.1). La finance comportementale n’en a pas.

Calcul du rapport

Famille AQE

Action

Médiane, quartiles, moyenne, maximum

F10.1

Rattacher ; convention de quantile figée

Parts, concentration, plus grosse ligne

F10.1, F9.1

Rattacher

Écarts entre trades, jours de Paris

F1.1

Rattacher

Fenêtres, médiane appariée, écart de rythme

F10.4, F11.9

Rattacher

Lots et couples (consommation des achats les plus anciens)

F6.10

Rattacher à la méthode de coût FIFO

Durées, gains et pertes, aller-retour, suivi après un lot clos

Aucune (à créer)

Ajouter la sous-section F4.13 « comportement des investisseurs »

Bancs de capital et de prix

F12.1, F12.6, F19.4

Rattacher ; définition à vérifier

Niveaux Établi, Indicatif, Non établi

F19.11

Aligner avec confidence_status sans les confondre

La sous-section F4.13 (proposée) couvrirait : durées de détention, effet de disposition, rotation, aller-retour, suivi après clôture, concentration, avec ses pièges (causalité non établie, petits effectifs).

5.11 Prévisions

L’AQE fournit les modèles de prévision (F12), les références simples, les métriques (F12.6) et le backtest de protocole (F19.4).

Le module 4 enregistre la prévision de façon immuable avec le manifeste des données et les références de méthodes.

L’évaluation produit une enveloppe rattachée au résultat de la prévision.

Source Data fournit la valeur observée à l’échéance telle qu’elle était disponible.

5.12 Tests partagés

Un cas de référence est un fichier dans aqe/tests/golden, référencé par la fiche (empreinte).

La même exécution de test sert deux fois : vérifier l’implémentation et prouver la reproductibilité de la fiche (critère 4 de la validation).

Un changement de fiche ou de méthode relance les tests partagés.

Un test qui échoue empêche la fiche d’être validée et marque la méthode non vérifiée.

5.13 Décisions ouvertes de l’intégration

Réf

Décision

Recommandation

V-AR-02

Langage et hébergement du service AQE

Python en service séparé ; à décider

V-AR-04

Où vit le registre des méthodes AQE

Dans le projet de l’AKB (schéma séparé) pour garder l’intégrité référentielle ; à décider

V-AR-06

Politique de statuts à l’exécution

Option B, avec exception pour les paramètres critiques

V-AR-07

Langue canonique des fiches et clés

À décider (français ou anglais)

V-AR-08

Conservation des instantanés de données

À décider selon l’espace disponible
