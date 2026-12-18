Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 7 — Qualité, sécurité et exploitation

Partie 7 — Qualité, sécurité et exploitation

7.1 Matrice de tests et de contrôles

Source

Contrôles

Tests d’acceptation

Où

AQE

Préconditions, codes typés

Cas de référence, propriétés, différentiels, non-régression

aqe/tests

Module 1

CK-01 à CK-12

T1 à T12

M1 section 11

Module 2

CK-LB-01 à CK-LB-13

T-LB-01 à T-LB-16

M2 section 13

Module 3

KC-01 à KC-18

T-KN-01 à T-KN-16

M3 section 13

Module 4

GC-01 à GC-18

T-GV-01 à T-GV-16

M4 section 17

Bout en bout

Contrôles cumulés

Parcours A à F

Guide partie 4 ; tests/e2e

7.2 Liste de revue de sécurité

N°

Point

Contrôle

1

Toutes les tables ont le contrôle de lignes activé et une politique

Test automatique qui échoue sinon

2

Aucune clé de service côté client

Analyse du code client et des variables

3

Aucun secret dans le dépôt, les journaux, les prompts

Analyse de secrets à chaque modification

4

Chaque composant n’a que ses droits (moindre privilège)

Test de la matrice de droits

5

Le journal d’événements est append-only et chaîné

T-GV-02, T-GV-03

6

La garde bloque les classes de données non autorisées

T-GV-05

7

Un texte lu ne déclenche aucun outil

T-LB-08

8

Les agents n’ont aucun accès aux tables du jeu

Test d’accès

9

La recherche applique les droits avant le classement

T-GV-14

10

Les fichiers PDF sont traités avec limites de taille et de temps

Test de PDF volumineux ou malformé

11

Les messages sont validés par schéma

Tests de contrat

12

Les rapports d’essai ne sont jamais exposés comme publiés

Test d’affichage

13

Les journaux ne contiennent pas de données de joueurs

Analyse des journaux

14

Les sauvegardes existent et ont été restaurées au moins une fois

Procédure testée

7.3 Sauvegardes et reprise

Définir la fréquence de sauvegarde selon le plan d’hébergement (À vérifier, V-GV-03).

Tester la restauration dans un projet de test avant la mise en production.

La chaîne d’empreintes du journal doit être vérifiée après restauration.

Les fichiers du stockage sont sauvegardés séparément ; leurs empreintes sont dans les tables.

Un plan de reprise liste l’ordre de remise en service : base, politiques, journal, registres, adaptateurs, agents.

7.4 Coûts et plafonds

Les coûts sont suivis par tâche, par modèle et par service externe (gov_runs).

Des plafonds par tâche et par période sont des règles du backend ; une règle de repli est définie pour chaque plafond.

Les API à budget quotidien (par exemple OpenAlex) ont un plafond local inférieur à celui du fournisseur.

Aucune contrainte de prix n’est imposée à la conception, mais le suivi est en place dès la phase 1.

Les coûts d’hébergement, de stockage et d’OCR sont suivis séparément.

7.5 Protocole d’évaluation Standard et Premium

Les gains de qualité annoncés pour le Premium (de 0 à 25 % selon le type de tâche) sont des hypothèses de conception, pas des mesures. Le protocole ci-dessous les teste sur des tâches réelles.

Étape

Contenu

1

Choisir cinq types de rapports : analyse financière d’entreprise, étude sectorielle, analyse macroéconomique, confrontation d’études contradictoires, étude prospective à scénarios

2

Produire chaque rapport dans les deux modes avec les mêmes sources et les mêmes données de départ

3

Évaluer selon la grille commune ; examiner erreurs importantes, omissions, solidité des conclusions, corrections nécessaires

4

Mesurer le coût réel : tous les appels de tous les modèles, la préparation documentaire, l’OCR, les reprises

5

Déterminer les types de tâches pour lesquels le Premium apporte un avantage suffisant ; calculer le coût par tâche réussie

Critère

Pondération

Exactitude factuelle et qualité des sources

30 %

Profondeur du raisonnement

25 %

Qualité des hypothèses et contre-arguments

15 %

Exactitude des calculs

15 %

Clarté et qualité du rapport final

15 %

Total

100 %

7.6 Indicateurs de suivi

Domaine

Indicateur

Cible

Traçabilité

Part des objets publiés avec provenance ; part des exécutions enregistrées

100 %

Intégrité

Succès de la vérification de chaîne

100 %

Recherche

Rappel sur le jeu de questions ; exactitude des citations

Rappel mesuré ; citations 100 %

Connaissance

Fiches Validated avec au moins deux sources indépendantes ; âge depuis la dernière vérification ; arriéré de revue

Suivi par type

Prévision

Prévisions évaluées dans les temps ; apport par rapport à la référence

Couverture ; apport mesuré

Exploitation

Battements manquants ; retard d’index ; occupation de la base

Zéro battement manquant ; seuils

Coût

Coût par tâche et par modèle

Suivi continu

7.7 Gestion des incidents

Niveau

Exemple

Réaction

Critique

Rupture de chaîne du journal ; fuite de données ; clé exposée

Arrêter les écritures concernées, alerter, enquêter, restaurer, consigner

Élevé

Tâche planifiée arrêtée ; source en panne prolongée ; plafond de coût atteint

Alerte, diagnostic dans la journée, correction ou repli

Moyen

Limite d’API atteinte ; document écarté à tort

Journal, correction à la prochaine étape

Chaque incident critique donne lieu à un compte rendu : cause, effet, correction, prévention.

Les corrections modifient les spécifications si elles révèlent un manque.
