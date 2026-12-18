# AKB Module 1 — Asset Play Reports

Extrait texte du document Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`. Les V-01 à V-12 ne sont pas tous clos.

ASSET IA · AKB
Module 1 : Asset Play Reports
Analyse de réalisation : fonctionnement, données, contrôles, pièges et plan
Rubrique
Détail
Statut
Analyse de conception v0.1, avant implémentation
Date
29 octobre 2026
Contenu
12 parties du rapport décomposées, 18 résultats inventoriés, 40 pièges (dont 5 critiques), 17 invariants, 12 tests d’acceptation, 11 étapes de réalisation
Convention des statuts
Décidé, Existant, Proposé, À vérifier (voir section 1.1)
Avertissement
Ce document décrit une conception. Il n’affirme pas que les composants existent dans le code, sauf mention « Existant » confirmée par l’utilisateur ou par le rapport AAI v3.
Table des matières
Word propose de mettre à jour les champs à l’ouverture : répondre « Oui » pour recalculer les numéros de page.

1. Synthèse	4
1.1 Objet du module et convention des statuts	4
1.2 Les décisions de conception à retenir	4
1.3 Ce que le rapport AAI v3 nous apprend	5
1.4 Sources de cette analyse	5
2. Contexte et périmètre	6
2.1 Place du module dans l’AKB	6
2.2 Ce que l’on sait d’Asset Play	6
2.3 Distinctions fondamentales	7
3. Anatomie du rapport AAI v3	8
3.1 Les 12 parties	8
3.2 Les 18 résultats stockés	8
3.3 Les trois niveaux de preuve	9
3.4 Règle d’attribution du niveau	9
3.5 Paramètres de protocole du rapport	10
3.6 Vocabulaire du rapport	10
4. Chaîne de réalisation de bout en bout	12
4.1 Les étapes	12
4.2 Qui fait quoi	12
4.3 Le contrôle du 22 octobre	13
4.4 Cadence, essais et versions	13
5. Modèle de données	14
5.1 Les objets	14
5.2 Les champs de chaque objet	14
5.3 Relations entre objets	16
5.4 Exemple de rapport stocké en JSON	16
5.5 Identifiants	17
5.6 Tables proposées dans la base	17
6. Statuts, qualification et promotion	18
6.1 Trois axes de statut à ne pas confondre	18
6.2 Porte de promotion vers le Core Knowledge	18
6.3 Ce qui n’est jamais promu	18
7. Stockage, indexation et recherche	19
7.1 Ce qui est conservé	19
7.2 Supabase : options	19
7.3 Indexation	19
7.4 Questions que le module doit savoir traiter	20
7.5 Versions	20
7.6 Conservation	20
8. Accès, sécurité et données personnelles	21
8.1 Qui accède à quoi	21
8.2 Règles de sécurité	21
8.3 Données des joueurs	21
9. Relations avec les autres composants	22
9.1 Rattachement des calculs du rapport à l’AQE	22
9.2 La boucle de prévision	22
10. Registre des pièges et risques du module	24
11. Contrôles et tests d’acceptation	26
11.1 Invariants vérifiés sur le rapport AAI v3	26
11.2 Contrôles d’entrée de l’AKB	26
11.3 Tests d’acceptation	27
12. Décisions, propositions et points à vérifier	28
12.1 Décisions de l’utilisateur	28
12.2 Propositions de cette analyse	28
12.3 À vérifier	29
13. Plan de réalisation	30
Suite du travail	30

1. Synthèse
1.1 Objet du module et convention des statuts
	•	Le module 1 conserve, relie et rend retrouvables les rapports que produit Asset Play sur le comportement des joueurs.
	•	Il garde avec chaque rapport le protocole qui l’a produit (copie figée, fenêtres, seuils) et le niveau de preuve de chaque résultat.
	•	Il ne transforme jamais un résultat comportemental en connaissance générale sans qualification.
	•	Il ne remplace ni l’AQE (qui calcule), ni la Research Library (qui conserve les études), ni le Core Knowledge (qui structure les connaissances).

Statut
Signification
Décidé
Exprimé par le porteur du projet dans ses réponses.
Existant
Constaté dans le rapport AAI v3 ou confirmé comme déjà en place.
Proposé
Proposition de conception de cette analyse, à valider.
À vérifier
Fait inconnu ou non confirmé : à contrôler dans le code, les configurations ou les documents.
1.2 Les décisions de conception à retenir
N°
Décision
Statut
Pourquoi
D1
Le JSON structuré est la source de vérité d’un rapport ; le texte ou HTML envoyé par mail en est un rendu dérivé
Proposé
Le texte exporté du rapport aplatit les graphiques ; la recherche et la comparaison ont besoin des chiffres structurés
D2
Un rapport publié est immuable : toute correction crée une nouvelle version, l’ancienne est conservée
Proposé
Une conclusion déjà utilisée ne doit pas disparaître silencieusement
D3
Chaque rapport pointe vers un rapport de référence explicite, jamais vers « le dernier »
Proposé
Le rapport du 21 octobre s’est comparé à un rapport écrit cinq secondes plus tôt (douze écarts faussement à zéro)
D4
Les rapports d’essai (développement) sont marqués « essai » et exclus des comparaisons et de la promotion
Proposé
Les cinq rapports du 21 octobre sont des essais de création
D5
Trois axes de statut restent séparés : niveau du résultat, statut de connaissance, confiance
Proposé
« Établi » signifie « recalculé sur la copie », pas « validé » ni « confiance élevée »
D6
Aucun résultat d’Asset Play ne devient connaissance générale sans qualification ; le comportement des joueurs reste une catégorie distincte
Décidé
Réponse 13
D7
Le seuil de publication d’une médiane collective (30 sujets) est conservé comme règle du module
Existant
Rapport AAI v3, partie 9
D8
Les chiffres sont calculés par du code déterministe ; un modèle de langage n’en invente ni n’en recalcule aucun
Décidé
Réponses 5, 27 et 40.6
D9
Le module stocke les résultats agrégés et le protocole, jamais les tables de trades individuels
Proposé
Le rapport ne contient que des agrégats ; l’AKB référence la copie sans la dupliquer
D10
Les données manquantes vont dans un registre « à collecter » ; elles ne sont jamais reconstituées par déduction
Existant
Rapport AAI v3, partie 12 ; registre à formaliser
D11
La structure en 12 parties est conservée comme référence des prochaines versions
Décidé
Réponse 6
D12
Supabase reste sur le plan gratuit ; un projet séparé pour l’AKB est recommandé
Décidé / Proposé
Plan gratuit décidé (réponse 10) ; projet séparé proposé
D13
L’envoi du dimanche est automatisé ; l’archivage dans l’AKB reste à construire
Existant
Réponse 7
D14
Le rapport peut passer en HTML ; la recommandation est HTML pour la lecture et JSON pour la conservation
Proposé
Le format n’est pas encore arrêté ; l’utilisateur est d’accord pour passer en HTML
1.3 Ce que le rapport AAI v3 nous apprend
Constat dans le rapport
Conséquence pour le module
Le rapport classe ses 18 résultats en Établi, Indicatif et Non établi
C’est déjà un système de statuts, mais il qualifie un calcul sur une copie. Il ne doit pas être confondu avec Candidate / Validated du Core Knowledge
Copie figée (21 oct, 10:17), fenêtres fixées avant lecture, seuil de 30 sujets
Ces paramètres de protocole sont des métadonnées obligatoires. Sans eux, un chiffre n’est pas reproductible
10 sujets, dont un fait 68,1 % des trades
Rien n’est promouvable en connaissance : le niveau le plus haut est « observation »
Rapport comparé à un rapport écrit cinq secondes plus tôt
Règle de référence explicite à inscrire dans le modèle de données
Historique manquant : cours avant juillet, lignes et cash par décision, rang daté
Cette liste « à collecter » devient le cahier des charges de la capture de données
Le texte exporté mélange les étiquettes des graphiques
Il faut stocker les résultats structurés, pas seulement le texte du mail
Le rapport s’appuie sur des « études stockées » qui ne sont pas relancées
Le rapport est un rendu de calculs déjà faits : le module doit référencer ces études, pas les recalculer
Un « contrôle du 22 octobre » est cité, de nature inconnue
À identifier puis à formaliser comme contrôle de réconciliation versionné
1.4 Sources de cette analyse
Document
Apport
Rapport de cadrage fonctionnel AKB V1
Définition des 4 modules, principes de conception, éléments à spécifier
Asset AI — Logique générale de fonctionnement
Rôle de chaque composant (Source Data, Investigations, AKB, AQE, Validation & Control, Response Engine)
Rapport de décision — Architecture IA retenue (28 octobre 2026)
3 modes (Automatique, Standard, Premium), répartition des modèles, règles de qualité
Rapport AAI v3 (copie du 21 octobre 2026, 10:17)
Le seul rapport Asset Play existant : 12 parties, 18 résultats à 3 niveaux de preuve
Réponses de cadrage (questions 13 à 40) et réponses complémentaires
Décisions, contraintes et points à vérifier exprimés par le porteur du projet
Catalogue de référence AQE
Familles de calcul, pièges, règles de routage, enveloppe de résultat

2. Contexte et périmètre
2.1 Place du module dans l’AKB
Il contient
Il ne contient pas
Il renvoie vers
Rapports et résultats comportementaux d’Asset Play
Les études de recherche internes et externes
Research Library
Protocole de production, version, historique de chaque rapport
Les connaissances générales validées
Core Knowledge
Niveau de preuve de chaque résultat, limites, lecture permise et interdite
L’index global, les droits d’accès, la gouvernance
Governance & Indexing
Registre des données à collecter
Les calculs (ils appartiennent à l’AQE)
AQE
Relations vers les études, méthodes et connaissances candidates
Les tables de trades individuels du jeu
Asset Play (source)
2.2 Ce que l’on sait d’Asset Play
Fait
Source
Statut
Asset Play est un jeu de simulation boursière : portefeuille fictif, informations de marché réelles obtenues par des API
Réponses de l’utilisateur
Existant
L’application a été codée par l’utilisateur ; elle est en début de vie
Réponses de l’utilisateur
Existant
Il existe des classements, des récompenses et des défis
Réponses de l’utilisateur
Existant
Un rapport est envoyé chaque dimanche par e-mail ; l’envoi est automatisé
Réponses de l’utilisateur
Existant
Un seul rapport existe (AAI v3) ; sa forme finale n’est pas arrêtée
Réponses de l’utilisateur
Existant
Le rapport n’est pas stocké dans Supabase ; il est envoyé en corps de texte par e-mail
Réponses de l’utilisateur
Existant
Période des trades : 30 mars au 21 octobre 2026 (206 jours)
Rapport AAI v3
Existant
Copie du 21 octobre 2026, 10:17 (Paris) : 730 trades, 10 sujets, 21 lignes de frais exclues, 31 trades postérieurs exclus
Rapport AAI v3
Existant
19 portefeuilles dans le dernier instantané, dont 10 entièrement en cash
Rapport AAI v3
Existant
Cours copiés : 393 points, 91 symboles, à partir du 13 juillet
Rapport AAI v3
Existant
Sources utilisées par Asset Play : Marketaux (actualités), FRED (séries économiques)
Réponses de l’utilisateur
Existant
Fournisseur exact des cours affichés, délai de diffusion, durée de l’historique
—
À vérifier
Plan Supabase actuel, région, extensions (pgvector)
Réponses de l’utilisateur
À vérifier
Mécanisme de production de la copie (script ou non) ; propriétaire de la correspondance joueur ↔ sujet
—
À vérifier
Nature du « contrôle du 22 octobre » cité dans le rapport
—
À vérifier
Les calculs sont-ils exclusivement du code ? Un modèle de langage intervient-il dans la rédaction ?
—
À vérifier
Conditions d’utilisation d’Asset Play, présence de mineurs, durée de conservation des données
—
À vérifier
2.3 Distinctions fondamentales
Notion
Ce qu’elle est
Ce qu’elle n’est pas
Rapport comportemental
Description de ce qu’ont fait les joueurs d’Asset Play sur une copie datée
Une preuve du comportement des investisseurs en général
Résultat simulé
Issu d’un portefeuille fictif, même avec des cours réels
Une performance réelle
Observation
Ce qui a été constaté dans la copie
Une explication
Hypothèse
Explication possible d’une observation
Un résultat
Résultat validé
Conclusion passée par un contrôle défini
Une vérité universelle
Connaissance réutilisable
Résultat documenté et qualifié, mobilisable dans une autre étude
Un rapport recopié
3. Anatomie du rapport AAI v3
3.1 Les 12 parties
N°
Partie
Question posée
Unité d’analyse
Principaux résultats
Niveau
Limites nommées
1
Décisions
Combien de trades, répartis comment ?
Trade ; sujet
730 trades ; achats 69,7 % ; ventes 30,3 % ; moyenne 73, médiane 9, maximum 497
Établi
Un sujet pèse 68,1 % ; la moyenne ne décrit pas l’activité habituelle
2
Temps entre deux décisions
Quel rythme de décision ?
Écart entre trades successifs (médiane par sujet)
0 jour calendaire ; médiane 31 secondes ; 53 paires d’aller-retour en 24 h
Établi
Le maximum de 36,4 jours est l’écart typique du sujet le plus espacé
3
Population
Les populations des fenêtres sont-elles comparables ?
Fenêtre ; sujet présent des deux côtés
4 fenêtres (129, 98, 278, 225 trades) ; 5 paires comparées
Établi
Les 5 lectures sont « populations différentes » ; médiane de tous ≠ médiane des présents
4
Lots
Comment les achats sont-ils clos ?
Couple (sujet × symbole) ; lot
163 couples ; 146 complets ; 214 lots clos ; 344 lots ouverts ; 17 couples exclus
Établi
Une vente supérieure aux achats exclut le couple ; le livre actuel n’est pas relu dans le passé
5
Après un lot clos
Un trade suit-il un lot clos ?
Lot ; sujet
74 lots suivis sur 194 (38,1 %) ; médiane des sujets 31,0 %
Indicatif
Aucune cause nommée ; 20 lots à fenêtre coupée sont écartés
6
Durées
Gains et pertes sont-ils gardés pareil ?
Lot ; sujet
Médiane 1,5 jour (lots clos) et 63 jours (lots ouverts) ; 81 gains, 121 pertes, 12 égaux ; écart +7,75 jours sur 4 sujets
Indicatif
Effet de disposition non confirmé ; 4 sujets seulement
7
Dernier instantané
À quoi ressemblent les portefeuilles ?
Portefeuille
3 lignes ouvertes ; plus grosse ligne 84,4 % du coût ; cash médian 100 % sur 19 portefeuilles
Établi (lignes) ; Indicatif (cash)
Coût et non valeur de marché ; pas un historique
8
Cours et Bitcoin
Les décisions réagissent-elles aux cours ?
Trade ; symbole
393 points ; 23 trades avec cours antérieur ; 0 à 24 h ; 49 trades Bitcoin
Non établi
La série commence le 13 juillet ; signal Bitcoin sous le seuil de 8 semaines
9
Groupes
Que montrent ligues et clans ?
Groupe
43 lignes de ligue (plus grand effectif 20) ; 1 clan de 4 membres
Établi (copie) ; Non établi (médianes)
Seuil de publication de 30 personnes non atteint
10
Du 20 au 21 octobre
Qu’est-ce qui a bougé ?
Rapport
722 → 730 trades ; 9 chiffres ont bougé, 3 non ; banc de capital sur 28 jours
Établi
Auto-comparaison à corriger ; le banc de capital n’établit pas une meilleure prévision
11
Niveau de chaque résultat
Que vaut chaque résultat ?
Ligne de résultat
18 lignes : 7 établies, 4 indicatives, 7 non établies
—
« Établi » qualifie le calcul sur la copie, pas la généralisation
12
Dehors
Qu’est-ce qui est laissé de côté ?
—
31 trades postérieurs ; 10 positions ouvertes après la copie ; courbe minute ; éléments à collecter
Non établi
Le reconstituer à partir du dernier livre inventerait un passé
3.2 Les 18 résultats stockés
N°
Niveau
Résultat
Énoncé
Partie
1
Établi
Volume
730 trades, achats 69,7 %, ventes 30,3 %
1
2
Établi
Trades par sujet
Moyenne 73, médiane 9, maximum 497
1
3
Établi
Deux écarts
0 jour calendaire, et 31 secondes
2
4
Établi
Mêmes sujets
Population 129 puis 5. Sujet présent 129 puis 235
3
5
Établi
Lots
146 couples, 214 lots clos dans 77 couples, 17 exclus
4
6
Établi
Instantané
3 lignes, plus grosse ligne 84,4 % du coût
7
7
Établi
Groupes copiés
Ligue 20, clan 4, rien de publié
9
8
Indicatif
Cash
Médiane 100 % sur 19 portefeuilles
7
9
Indicatif
Après un lot clos
74 lots sur 194. Médiane des sujets 31,0 %
5
10
Indicatif
Durée
+7,75 jours sur 4 sujets. Hypothèse non confirmée
6
11
Indicatif
Banc de capital
Erreur médiane 0. Égalité, pas une supériorité
10
12
Non établi
Gains réalisables
Cours des positions non vendues manquant
6
13
Non établi
Réactions
0 cours à 24 heures. 1 heure et 7 jours fermés
8
14
Non établi
Risque dans le temps
Volatilité, drawdown, exposition
—
15
Non établi
Rang
Aucun historique daté
9
16
Non établi
Signal Bitcoin
7 points de cours, 1 semaine, seuil de 8
8
17
Non établi
Médianes collectives
Seuil de 30 sujets
9
18
Non établi
Déplacement hebdomadaire
Le rapport du 21 octobre ne mesure pas une semaine
10
3.3 Les trois niveaux de preuve
Niveau
Définition
Exemples
Limite
Établi
Le chiffre peut être recalculé sur la copie, avec une unité claire et des exclusions nommées
Volume, trades par sujet, lots, instantané, groupes copiés
Ne dit rien de la généralisation au-delà de la copie
Indicatif
Le chiffre est stocké, mais la question qu’il suggère reste ouverte (peu de sujets, hypothèse non confirmée, comparaison à égalité)
Cash, après un lot clos, durée, banc de capital
Ne peut pas être cité comme un effet démontré
Non établi
Le chiffre n’existe pas, par manque d’historique, de cours ou d’effectif
Réactions, risque dans le temps, rang, signal Bitcoin, médianes collectives
Doit renvoyer à l’élément à collecter correspondant
3.4 Règle d’attribution du niveau
Si
Alors
Un seuil d’effectif n’est pas atteint (moins de 30 sujets pour une médiane collective)
Non établi (la valeur n’est pas publiée)
Une donnée nécessaire n’a jamais été copiée (cours avant la décision, rang daté)
Non établi, avec renvoi au registre à collecter
Le calcul est reproduit sur la copie mais ne porte que sur quelques sujets (4 pour l’écart de durée)
Indicatif
Le résultat est une égalité contre une référence (banc de capital : erreur médiane 0)
Indicatif, avec mention « égalité, pas une supériorité »
Le calcul est reproduit sur la copie, avec une unité claire et des exclusions nommées
Établi
3.5 Paramètres de protocole du rapport
Paramètre
Valeur
Partie
Fixé quand
Heure de la copie
21 octobre 2026, 10:17, heure de Paris
Toutes
À la prise de la copie
Période des trades
30 mars au 21 octobre 2026 (206 jours)
Toutes
Par la copie
Fenêtres de population
4 fenêtres sans chevauchement : 51, 51, 51 et 53 jours
3
Fixées avant la lecture
Fenêtre après un lot clos
7 jours écoulés après l’heure de clôture, même sujet, même symbole
5
Choisie avant de compter (catalogue)
Aller-retour
Achat puis vente du même symbole, au plus 24 heures plus tard
2
Dans le catalogue
Seuil de publication d’une médiane collective
30 sujets (des personnes, pas des trades)
9
Règle de publication
Seuil du signal Bitcoin
8 semaines de points de cours
8
Dans le catalogue
Banc de capital
28 jours tenus à l’écart (24 septembre au 21 octobre), 20 sujets, 3 références, règle d’égalité « garder »
10
À vérifier : définition exacte
Méthode des lots
Une vente consomme les achats les plus anciens du même sujet et du même symbole ; couple exclu si la vente dépasse la quantité ouverte
4
Règle de calcul
Fuseau et jours
Jours calendaires de Paris
2, 6
Convention
Exclusions
21 lignes de frais de clan ou de pseudo hors des 730 trades ; 31 trades postérieurs à 10:17
1, 12
Règle de copie
Rapport de référence
Dernier rapport d’un jour antérieur (règle posée après l’incident du 21 octobre)
10
Règle de comparaison
Unité des médianes
Le sujet (jamais le trade)
Toutes
Règle de lecture
Contrôle
Écarts à zéro sur les trades, la moyenne et les lots (contrôle du 22 octobre)
11
À vérifier : nature et auteur
3.6 Vocabulaire du rapport
Terme
Définition
Copie
Photographie séparée du jeu, prise à une heure précise. Les études décrivent cette photographie.
Sujet
Un joueur rendu anonyme dans la copie.
Trade de marché
Un achat ou une vente, daté à l’heure de Paris. Les frais de clan ou de pseudo n’en font pas partie.
Établi
Le chiffre a été recalculé sur cette copie. Ce n’est pas une confiance élevée.
Indicatif
Le chiffre est stocké, et la question qu’il suggère reste ouverte.
Non établi
Le chiffre n’existe pas, parce qu’il manque l’historique.
Fenêtre
Bloc de temps fixé avant la lecture, sans chevauchement.
Couple
Suite des achats et des ventes d’un sujet sur un symbole.
Lot
Tranche d’un couple : part d’un achat déjà vendue (lot clos) ou reste encore ouvert.
Suivi
Au moins un trade du même symbole dans les sept jours après un lot clos.
Aller-retour
Achat puis vente du même symbole, au plus 24 heures plus tard.
Instantané
Dernière photo disponible des lignes ouvertes, du coût et du cash. Ce n’est pas un historique.
Banc
Test de comparaison fixé à l’avance (banc de capital, banc de prix).
Notionnel
Montant d’un trade ou d’un lot, par opposition à son nombre.
Écart interquartile
Différence entre le quartile 75 et le quartile 25.
Médiane appariée
Médiane calculée sur les seuls sujets présents des deux côtés d’une comparaison.
AAI
Asset AI : nom de la version du rapport (AAI v3).
4. Chaîne de réalisation de bout en bout
4.1 Les étapes
Les étapes 1 à 7 existent en partie dans Asset Play (le mécanisme exact reste à vérifier) ; les étapes 8 à 12 sont à construire.
N°
Étape
Entrée
Traitement
Sortie
Responsable
Nature
Contrôles
Statut
1
Copie figée
Base du jeu
Photographie à heure fixe ; exclusion des événements postérieurs
Copie datée
Asset Play (mécanisme à vérifier)
Déterministe
Horodatage ; comptes (730 trades, 21 frais exclus)
Existant
2
Études
Copie
Calculs : décisions, temps, population, lots, après un lot clos, durées, instantané, cours, groupes
Résultats stockés par étude
Pipeline d’Asset Play
Déterministe (à vérifier)
Unités séparées ; exclusions nommées
Existant
3
Contrôle de réconciliation
Études et copie
Recalcul de contrôle de chiffres clés ; écarts
Écarts constatés (0)
Inconnu (contrôle du 22 octobre)
À vérifier
Écarts à zéro sur trades, moyenne, lots
À vérifier
4
Niveau de preuve
Résultats
Attribution Établi, Indicatif ou Non établi
18 lignes qualifiées
Pipeline d’Asset Play
Règles
Chaque ligne a un niveau et un énoncé
Existant
5
Assemblage et rédaction
Études stockées
Composition des 12 parties et du texte explicatif
Rapport
Pipeline d’Asset Play
À vérifier (code ou modèle de langage)
Aucun passage relancé ; écarts à zéro
Existant
6
Rendu
Rapport
Corps de texte du mail ; HTML possible
Message
Pipeline d’Asset Play
Déterministe
—
Existant (texte)
7
Envoi
Message
E-mail du dimanche
Message envoyé
Planificateur automatisé
Déterministe
—
Existant
8
Archivage dans l’AKB
JSON, rendu, protocole
Dépôt immuable avec empreinte et relations
Enregistrement AKB
Module 1
Déterministe
Idempotence ; empreinte
À construire
9
Validation d’entrée
Enregistrement
Contrôle de schéma, invariants, niveaux, seuils
Accepté ou refusé
Governance & Indexing, Validation & Control
Déterministe
Codes d’erreur typés
À construire
10
Indexation
Enregistrement accepté
Métadonnées, résultats, sections
Index
Governance & Indexing
Mixte
Identifiants stables
À construire
11
Consultation
Question d’un agent ou de l’utilisateur
Recherche puis restitution avec niveaux et limites
Réponse
Orchestrateur, Response Engine
Mixte
Niveau repris dans la réponse
À construire
12
Évaluation de promotion
Résultats cumulés de plusieurs rapports
Éligibilité à une connaissance candidate
Candidate ou refus
Validation humaine
Humain
Seuils d’effectif, protocole constant
À construire
4.2 Qui fait quoi
Composant
Responsabilité dans ce module
Ne fait pas
Asset Play (pipeline de rapport)
Produit la copie, les études, le rapport et l’envoi
Ne stocke pas durablement les rapports aujourd’hui
Module 1 — Asset Play Reports
Conserve, versionne et relie les rapports, études et résultats
Ne calcule pas ; ne décide pas qu’un résultat est une connaissance
Governance & Indexing
Valide l’entrée, indexe, journalise, gère les versions et les accès
Ne produit pas de contenu
AQE
Reprend à terme les calculs reproductibles du rapport
Ne stocke pas les rapports
Asset Investigation
Exploite les rapports pour étudier le comportement des utilisateurs
N’écrit pas dans un rapport publié
Orchestrateur
Décide quand consulter le module et avec quels contrôles
Ne contient pas de connaissance
Validation & Control
Vérifie provenance, unités, cohérence, niveaux, seuils
Ne valide pas une connaissance à la place de l’humain
Response Engine
Restitue les résultats avec leurs niveaux et leurs limites
Ne modifie aucun chiffre ; ne transforme pas un Indicatif en Établi
Source Data
Fournit les données qui manquent (cours, positions, rangs) quand elles seront collectées
Ne reconstitue pas le passé par déduction
4.3 Le contrôle du 22 octobre
Le rapport cite un contrôle dont l’utilisateur ne connaît pas la nature. Voici ce que l’on peut dire à partir du texte, et ce qu’il faut faire.
Ce que dit le rapport
Lecture
À faire
Le rapport cite « études stockées et contrôle du 22 octobre 2026 »
Un contrôle a eu lieu le 22 octobre, après la copie du 21 octobre
Retrouver qui ou quoi l’a lancé
« Aucun passage n’a été relancé pour ce rapport »
Les études n’ont pas été recalculées pour ce rapport
Confirmer que le rapport lit des études déjà calculées
« Les écarts de contrôle sur les trades, la moyenne et les lots étaient à zéro »
Trois chiffres au moins ont été comparés à un recalcul indépendant
Documenter ce qui a été recalculé et avec quel code
L’utilisateur ne connaît pas ce contrôle
Il a pu être fait par un script, une session de développement ou un outil d’assistance au code
Chercher dans l’historique du dépôt, les scripts et les journaux autour du 22 octobre
—
Le contrôle n’est pas encore une étape formelle du pipeline
Le formaliser : contrôle de réconciliation versionné, avec tolérance, résultat enregistré et lien vers le rapport
4.4 Cadence, essais et versions
Règle proposée pour les rapports du même jour
Un rapport est « publié » seulement s’il est envoyé selon la cadence du dimanche. Tous les autres sont des « essais ».
Les essais restent consultables, mais ne servent jamais de référence, ne sont pas comparés entre eux et ne contribuent pas à la promotion.
Les cinq rapports du 21 octobre sont à marquer comme essais ; ils peuvent être conservés ou supprimés.

État
Sens
Modifiable
Transitions
Brouillon
Rapport produit, non envoyé
Modifiable
Essai ou Publié
Essai
Rapport de développement (par exemple les cinq du 21 octobre)
Modifiable ; conservé ou supprimé au choix
—
Publié
Rapport envoyé selon la cadence du dimanche
Immuable
Remplacé
Remplacé
Une version corrigée existe
Conservé, non modifiable
—
Retiré
Retrait exceptionnel avec motif obligatoire
Conservé, non modifiable
—
5. Modèle de données
5.1 Les objets
Objet
Définition
Exemple (AAI v3)
Immuable
Clé
Copie
Photographie du jeu à une heure précise
Copie du 21 octobre 2026, 10:17
Oui
snapshot_id
Étude
Calcul d’un thème sur une copie, avec méthode, paramètres et unité
Étude « lots » sur la copie du 21 octobre
Oui
study_id
Résultat
Une ligne chiffrée avec son niveau de preuve
« Volume : 730 trades » (Établi)
Oui
result_id
Rapport
Assemblage de résultats en 12 parties, avec version et référence
AAI v3 du 21 octobre
Oui une fois publié
report_id
Rendu
Forme lisible du rapport (texte ou HTML)
Corps du mail
Oui
render_id
Contrôle
Vérification de cohérence et son résultat
Contrôle du 22 octobre (écarts à zéro)
Oui
check_id
Envoi
Trace de diffusion du rapport
Envoi du dimanche par e-mail
Oui
delivery_id
Protocole
Paramètres fixés avant la lecture
Fenêtres de 51 jours, seuil de 30 sujets
Versionné
protocol_id
Élément à collecter
Donnée absente à capturer à l’avenir
Cours avant chaque décision
Statut modifiable
backlog_id
Lien
Relation typée entre deux objets
Un rapport remplace un autre
Oui
link_id
5.2 Les champs de chaque objet
Copie
Champ
Type
Obligatoire
Exemple ou règle
snapshot_id
Texte
Oui
Identifiant stable
taken_at
Horodatage UTC (et affichage Paris)
Oui
21 octobre 2026, 10:17 Paris
period_start / period_end
Dates
Oui
30 mars et 21 octobre 2026
counts
Objet
Oui
trades 730 ; sujets 10 ; frais exclus 21 ; trades postérieurs exclus 31
excluded
Liste
Oui
Ce qui est dehors et pourquoi
hash
Texte
Oui
Empreinte du contenu de référence
producer
Texte
Non
Script ou outil de production (à vérifier)
Étude
Champ
Type
Obligatoire
Exemple ou règle
study_id, snapshot_id
Texte
Oui
Lien vers la copie
kind
Valeur fermée
Oui
decisions, temps, population, lots, apres_lot, durees, instantane, cours, groupes, banc_capital, banc_prix
method
Texte
Oui
method_id et version du code (lien AQE à terme)
parameters
Objet
Oui
fenêtres, seuils, fuseau
unit
Valeur fermée
Oui
trade, sujet, couple, lot, portefeuille
results
Objet
Oui
Résultats chiffrés
computed_at
Horodatage
Oui
Date du calcul (test de fraîcheur)
Résultat
Champ
Type
Obligatoire
Exemple ou règle
result_id, study_id
Texte
Oui
—
key
Texte
Oui
volume, trades_par_sujet, ecarts, memes_sujets, lots, instantane, groupes, cash, apres_lot, duree, banc_capital, gains_realisables, reactions, risque, rang, signal_bitcoin, medianes_collectives, deplacement_hebdo
statement
Texte
Oui
Énoncé lisible
value
Objet
Non
Valeurs structurées (absentes si Non établi)
unit
Valeur fermée
Oui
Unité d’analyse
level
Valeur fermée
Oui
etabli, indicatif, non_etabli
n
Entier
Oui
Effectif concerné (sujets, lots, couples)
reason
Texte
Si Non établi
Cause : historique manquant, seuil non atteint
allowed_reading
Texte
Oui
Lecture permise (« décrit cette copie »)
forbidden_reading
Texte
Oui
Lecture interdite (« n’établit pas un effet de disposition »)
Rapport
Champ
Type
Obligatoire
Exemple ou règle
report_id
Texte
Oui
Identifiant stable
type, version_label
Texte
Oui
AAI, v3
structure_version
Texte
Oui
12 parties, version de la structure
kind
Valeur fermée
Oui
essai ou publié
status
Valeur fermée
Oui
brouillon, essai, publié, remplacé, retiré
snapshot_id
Texte
Oui
Copie utilisée
reference_report_id
Texte
Oui sauf premier rapport
Rapport de référence explicite
protocol_id
Texte
Oui
Protocole appliqué
created_at, sent_at
Horodatages
Oui
Création et envoi
language
Texte
Oui
fr (en possible)
hash
Texte
Oui
Empreinte du JSON
supersedes
Texte
Si correction
Version remplacée
promotion_eligibility
Objet
Oui
Calculé : effectif, protocole constant, rapports successifs
Contrôle et envoi
Champ
Type
Obligatoire
Exemple ou règle
check_id, report_id
Texte
Oui
—
performed_at, performed_by
Horodatage, texte
Oui
Auteur ou outil (à identifier pour le contrôle du 22 octobre)
scope
Liste
Oui
trades, moyenne, lots
tolerance, deviations
Nombres
Oui
Écarts constatés (0)
outcome
Valeur fermée
Oui
passé, échoué, non applicable
delivery_id, channel
Texte
Oui
Canal d’envoi (e-mail)
scheduled_for, sent_at, status
Horodatages, texte
Oui
Dimanche prévu, envoi réel, statut
5.3 Relations entre objets
De
Relation
Vers
Remarque
Rapport
utilise
Copie
Un rapport décrit une et une seule copie
Rapport
contient
Résultat
Les 18 lignes de niveau de preuve
Résultat
calculé par
Étude
Un résultat vient d’une étude
Étude
porte sur
Copie
Une étude décrit une copie
Rapport
référence
Rapport
Rapport de référence explicite
Rapport
remplace
Rapport
Nouvelle version d’un rapport publié
Rapport
est rendu par
Rendu
Texte et HTML
Rapport
est contrôlé par
Contrôle
Contrôle de réconciliation
Rapport
est envoyé par
Envoi
Diffusion
Rapport
applique
Protocole
Paramètres fixés avant la lecture
Résultat
soutient
Connaissance candidate
Après passage de la porte de promotion
Résultat
manque de
Élément à collecter
Pour les résultats Non établi
Étude
applique
Méthode AQE
À terme, avec method_id et version
5.4 Exemple de rapport stocké en JSON
Extrait illustratif d’un enregistrement (valeurs de l’AAI v3). Les clés et les valeurs sont des propositions.
{
  "report_id": "apr-aai-20261021-v3",
  "type": "AAI", "version_label": "v3", "kind": "essai",
  "structure_version": "12-parties-1",
  "snapshot": { "taken_at": "2026-10-21T08:17:00Z", "trades": 730,
                 "subjects": 10, "fees_excluded": 21, "after_cutoff_excluded": 31 },
  "reference_report_id": "apr-aai-20261020-v3",
  "protocol": { "windows_days": [51, 51, 51, 53], "after_lot_days": 7,
                 "publish_threshold_subjects": 30, "round_trip_hours": 24 },
  "results": [
    { "key": "volume", "level": "etabli", "unit": "trade", "n": 730,
      "statement": "730 trades, achats 69,7 %, ventes 30,3 %",
      "allowed_reading": "decrit cette copie",
      "forbidden_reading": "activite habituelle des joueurs" },
    { "key": "signal_bitcoin", "level": "non_etabli", "unit": "trade", "n": 49,
      "reason": "7 points de cours sur 1 semaine, seuil de 8" }
  ]
}
5.5 Identifiants
Objet
Schéma proposé
Exemple
Copie
apc-AAAAMMJJ-HHMM
apc-20261021-1017
Étude
aps-<copie>-<thème>
aps-20261021-1017-lots
Résultat
<étude>.<clé>
aps-20261021-1017-lots.lots
Rapport
apr-<type>-AAAAMMJJ-<version>
apr-aai-20261021-v3
Rendu
<rapport>-<format>
apr-aai-20261021-v3-html
5.6 Tables proposées dans la base
Table
Rôle
Colonnes principales
ap_snapshots
Copies figées
snapshot_id, taken_at, period, counts, excluded, hash
ap_studies
Études par copie
study_id, snapshot_id, kind, method, parameters, unit, results, computed_at
ap_results
Lignes de résultat
result_id, study_id, key, statement, value, unit, level, n, reason, allowed_reading, forbidden_reading
ap_reports
Rapports
report_id, type, version_label, kind, status, snapshot_id, reference_report_id, protocol_id, created_at, sent_at, hash
ap_renders
Rendus du rapport
render_id, report_id, format, content (ou référence au stockage), hash
ap_checks
Contrôles
check_id, report_id, performed_at, performed_by, scope, tolerance, deviations, outcome
ap_deliveries
Envois
delivery_id, report_id, channel, scheduled_for, sent_at, status
ap_protocols
Protocoles versionnés
protocol_id, parameters, valid_from
ap_backlog
Registre à collecter
backlog_id, item, needed_for, status
ap_links
Relations typées
link_id, from_id, to_id, relation
6. Statuts, qualification et promotion
6.1 Trois axes de statut à ne pas confondre
Axe
Valeurs
Porté par
Question posée
À retenir
Niveau du résultat
Établi, Indicatif, Non établi
Asset Play (rapport)
Le calcul a-t-il été recalculé sur la copie ?
« Établi » = décrit cette copie. Ce n’est pas une confiance élevée
Statut de connaissance
Candidate, Under review, Validated, Contested, Deprecated
AKB (Core Knowledge)
La conclusion est-elle réutilisable hors du rapport ?
Validé selon une procédure définie, dans un périmètre donné
Confiance du résultat
confidence_status (élevé, moyen, faible, non calculable)
AQE (F19.11)
Le résultat est-il robuste (sensibilité, stabilité, accord entre méthodes) ?
Publié avec ses composantes, jamais en un seul chiffre
6.2 Porte de promotion vers le Core Knowledge
Cette échelle reprend vos quatre catégories (observation, hypothèse, résultat validé, connaissance réutilisable) et les statuts proposés pour le Core Knowledge. Le nombre de rapports successifs est une proposition à décider.
Étape
Condition
Qui
Livrable
Atteignable aujourd’hui ?
0. Observation
Tout résultat Établi ou Indicatif d’un rapport publié
Automatique
Rapport publié ; protocole et niveau enregistrés
Oui, pour les 18 lignes
1. Hypothèse
Une explication possible est formulée à partir d’une observation, sans chiffre nouveau
Agent ou humain
Hypothèse étiquetée comme telle ; lien vers l’observation
Possible, sans portée générale
2. Candidate
Effectif d’au moins 30 sujets ; protocole inchangé sur plusieurs rapports publiés successifs (proposition : au moins 4) ; aucun résultat contraire non traité
Contrôle automatique puis revue
Fiche candidate avec sources, périmètre, limites
Non : 10 sujets, 1 rapport
3. Under review
Examen de la fiche candidate : sources, méthode, biais, limites
Humain
Décision motivée
Non
4. Validated
Validation humaine ; périmètre explicite « joueurs d’Asset Play, période, version de protocole »
Humain
Fiche validée, date de dernière vérification
Non
5. Connaissance générale
Résultat confirmé hors d’Asset Play ou sur un échantillon représentatif
Humain, avec études externes
Fiche dans le Core Knowledge, catégorie séparée des connaissances économiques
Non, hors périmètre de la V1
6.3 Ce qui n’est jamais promu
	•	Un résultat Non établi.
	•	Un résultat d’un rapport d’essai.
	•	Un résultat issu d’un échantillon de moins de 30 sujets présenté comme un comportement général.
	•	Un résultat dont le protocole a changé entre deux rapports sans documentation de la rupture.
	•	Un résultat contredit par un résultat plus récent non traité.
	•	Un résultat dont la seule source est un résumé en langage naturel.
7. Stockage, indexation et recherche
7.1 Ce qui est conservé
Élément
Rôle
Emplacement
Immuable
Statut
JSON structuré du rapport
Source de vérité : résultats, niveaux, protocole, relations
Base de données (champ structuré)
Oui
Proposé
Rendu HTML
Version lisible, avec les niveaux repris
Base ou stockage de fichiers
Oui
Proposé
Texte brut
Version alternative du mail
Base
Oui
Proposé
Empreinte (hash)
Détecte toute modification
Base
Oui
Proposé
Référence de la copie
Identifiant, heure, périmètre, empreinte ; pas les tables de trades
Base
Oui
Proposé
Études stockées
Résultats et paramètres de chaque étude
Base
Oui
Proposé ; stockage actuel à vérifier
Tables de trades individuels
Données de joueurs de la copie
Restent côté Asset Play
—
Proposé
Embeddings
Index sémantique des sections narratives uniquement
Base (pgvector, à confirmer)
Régénérables
Proposé ; envoi à un fournisseur à décider
7.2 Supabase : options
Option
Avantages ou faits
Limites
Statut
Projet séparé pour l’AKB
Isole les données du jeu ; cycles de vie différents ; préparation d’une offre entreprise
Un projet de plus à maintenir ; limites du gratuit
Proposé
Même projet, schéma séparé
Aucun projet supplémentaire
Clés, sauvegardes et accès partagés avec le jeu en production
Alternative
Plan gratuit
2 projets actifs ; 500 Mo de base par projet ; mise en pause après une semaine d’inactivité (vérifié en ligne le 29 octobre 2026)
Les embeddings saturent 500 Mo à partir de quelques dizaines de milliers de passages ; la pause d’un projet peu actif
Décidé (rester sur le gratuit)
Volume attendu
Un rapport hebdomadaire de quelques dizaines de ko de JSON
Non limitant pour ce module
Constat
7.3 Indexation
Niveau
Métadonnées
Mode de recherche
Usage
Rapport
Type, version, date, copie, statut (essai, publié), référence
Filtres SQL
Retrouver un rapport précis
Résultat
Clé, niveau, unité, effectif, valeur
SQL sur le JSON
Retrouver un chiffre et son niveau
Section (12 parties)
Titre, texte explicatif
Texte, puis sémantique (option)
Retrouver une explication
Protocole
Paramètres versionnés
SQL
Comparer deux rapports
Relations
Remplace, référence, soutient
Graphe de liens
Remonter la chaîne de preuve
7.4 Questions que le module doit savoir traiter
Question
Mécanisme
Résultat attendu
Quelle était la médiane de trades par sujet dans le rapport du 21 octobre ?
SQL sur les résultats
9, niveau Établi, effectif 10 sujets, source et copie
Quels résultats étaient non établis, et pourquoi ?
SQL sur level = non_etabli
Liste avec cause et élément à collecter
Comment le rythme de trading a-t-il évolué entre deux rapports publiés ?
Comparaison de deux rapports de même protocole
Écart, avec contrôle de comparabilité
Quels paramètres ont changé entre deux versions du rapport ?
Comparaison de protocoles
Liste des différences
Quels résultats sont éligibles à devenir connaissance candidate ?
Calcul d’éligibilité
Liste vide aujourd’hui, avec les conditions manquantes
Que disait le rapport avant sa correction ?
Chaîne de versions
Version remplacée conservée
Quels résultats dépendent d’une donnée à collecter ?
Lien résultat → élément à collecter
Priorités de capture
7.5 Versions
	•	Une version publiée n’est jamais modifiée ; une correction crée une version qui la remplace, avec motif.
	•	L’ancienne version reste consultable et liée à la nouvelle.
	•	Un changement de protocole (fenêtre, seuil, convention) crée une version de protocole et rend la comparaison avec les rapports antérieurs à déclarer ou à refuser.
	•	Un changement de structure (par exemple passage de 12 parties à une autre structure) incrémente structure_version.
	•	Chaque enregistrement conserve l’empreinte du JSON ; un rapport ré-importé à l’identique ne crée pas de doublon.
7.6 Conservation
Objet
Règle
Statut
Rapports publiés
Conservation longue (historique de l’analyse)
À décider
Rapports d’essai
Conservation courte ou suppression au choix de l’utilisateur
À décider
Copie complète
Reste côté Asset Play ; l’AKB garde la référence et l’empreinte
Proposé
Études stockées
Alignée sur le rapport qui les utilise
Proposé
Courbe minute du jeu
Rétention courte, non copiée (cité dans le rapport)
Existant
8. Accès, sécurité et données personnelles
8.1 Qui accède à quoi
Acteur
Droits
Statut
Utilisateur propriétaire
Lecture complète ; décision de promotion ; suppression des essais
Existant / Décidé
Orchestrateur
Recherche et lecture selon la tâche
Proposé
Asset Investigation
Lecture des rapports publiés ; propose des hypothèses
Proposé
Response Engine
Lecture pour restituer, avec niveaux et limites
Proposé
AQE
Lecture des paramètres et résultats ; écriture de ses propres résultats par un canal distinct
Proposé
Validation & Control
Lecture complète ; écriture du résultat de contrôle
Proposé
Pipeline Asset Play
Écriture par dépôt (création seulement, aucune modification)
Proposé
Futurs clients
Accès limité à leur périmètre ; hors V1
À décider
8.2 Règles de sécurité
	•	Les agents n’accèdent qu’à l’AKB ; ils n’ont aucun accès aux tables du jeu.
	•	Le pipeline d’Asset Play dépose en écriture seule, par une clé limitée côté serveur ; aucune clé de service dans une application cliente.
	•	Contrôle de lignes (RLS) activé sur toutes les tables du module.
	•	Journal des opérations : dépôt, validation, refus, consultation par agent, promotion.
	•	Les rapports d’essai ne sont jamais exposés comme des rapports publiés.
8.3 Données des joueurs
Règle ou point
Statut
Les rapports restent dans leur forme actuelle
Décidé
Les agents ne reçoivent que les rapports et résultats agrégés, jamais des tables de trades
Proposé
Règle de minimisation : n’envoyer à un fournisseur de modèle que ce que la tâche exige (réponse 23)
Décidé
Conditions d’utilisation d’Asset Play, présence de mineurs, propriétaire de la correspondance joueur ↔ sujet, durée de conservation
À vérifier
Envoi des rapports agrégés à Mistral Embed ou à un autre fournisseur
À décider
9. Relations avec les autres composants
9.1 Rattachement des calculs du rapport à l’AQE
Cette table montre que la plupart des calculs du rapport ont une famille AQE d’accueil. Un trou apparaît : aucune famille ne porte la finance comportementale (effet de disposition, rotation, concentration des joueurs).
Calcul du rapport
Famille AQE
Piège AQE à appliquer
Statut
Moyenne, médiane, quartiles, minimum, maximum, écart interquartile
F10.1
Convention de quantile à figer et à déclarer dans le rapport (T-: C-10)
Existant dans le pipeline ; à rattacher
Parts en pourcentage ; concentration d’un sujet (68,1 %) ; plus grosse ligne (84,4 %)
F10.1, F9.1 (HHI, poids)
Moyenne tirée par un sujet ; unité de la part
Existant
Écart entre trades successifs ; jour calendaire de Paris ; heures
F1.1 (calendriers)
Fuseaux et changement d’heure (T-10)
Existant
Fenêtres sans chevauchement ; médiane des sujets présents des deux côtés ; écart de rythme médian
F10.4 (tests appariés), F11.9 (panel)
Populations changeantes ; petits effectifs ; puissance
Existant ; à rattacher
Lots, couples, consommation des achats les plus anciens
F6.10 (méthodes de coût FIFO / LIFO / moyen)
Convention de coût explicite ; exclusions nommées
Existant
Durée de détention ; gain ou perte ; écart de durée ; aller-retour 24 h ; suivi après un lot clos
Aucune famille propriétaire (finance comportementale)
Effet de disposition non confirmé ; causalité
À placer : proposition F4.13 « comportement des investisseurs »
Proportions (parts de lots suivis)
F10.3 (intervalle de Wilson)
Wald près de 0 ou 1 ; petits effectifs
À rattacher
Cash, lignes ouvertes, coût ≠ valeur de marché
F9.1
Coût lu comme valeur ; instantané lu comme historique
Existant
Cours avant la décision ; réaction à 1 h, 24 h, 7 j
F4.10 (études d’événements), F11.1 (vintages)
Point-in-time ; cours vu par le joueur ≠ cours historique
Non établi aujourd’hui
Banc de capital et banc de prix ; références ; règle d’égalité
F12.1 (baselines), F12.6 (métriques), F10.5, F19.4
Égalité ≠ supériorité ; variable prédite à définir
Existant ; définition à vérifier
Signal Bitcoin et seuil de 8 semaines de points
F11.14 (qualification d’une série), F6
Historique minimal ; INSUFFICIENT_DATA
Non établi
Niveaux Établi, Indicatif, Non établi
F19.11 (confidence_status)
Un seul chiffre qui masque les composantes
À aligner
Contrôle de réconciliation (écarts à zéro)
F19.12 (golden tests, tests différentiels)
Contrôle non formalisé
À formaliser
Seuil de 30 sujets pour publier une médiane collective
F10.4 (puissance), F19.13 (INSUFFICIENT_DATA)
Effectif minimal
Existant
9.2 La boucle de prévision
Boucle décrite par l’utilisateur : données, prévision, enregistrement, résultat réel, évaluation, amélioration. Elle ne se limite pas au module 1 ; le tableau situe les responsabilités.
Étape
Composant
Contenu
1. Collecte des données
Source Data
Prix, indicateurs, actualités, rapports ; avec source, date, unités
2. Analyse et prévision
Modèles IA et AQE
Prévision avec hypothèses et horizon ; variable prédite définie
3. Enregistrement avant le résultat
AKB (journal horodaté immuable)
Horodatage, données utilisées, modèle, confiance, horizon, limites
4. Observation du résultat réel
Source Data
Donnée observée à l’échéance
5. Évaluation
AQE (F12.6, F19.4)
Erreur, comparaison à une référence simple et aux autres modèles
6. Amélioration
Agents, validation humaine
Enseignements conservés pour les analyses futures

Point
Analyse
Statut
Où placer le journal de prévisions ?
Proposition : dans Governance & Indexing, comme registre immuable horodaté. Le module 1 conserve seulement les évaluations propres à Asset Play (bancs de capital et de prix)
À décider
Que prédit-on exactement ?
Une valeur (+2 %), un intervalle ou une probabilité (70 %) ne sont pas équivalents ; la variable et son échéance doivent être fixées avant l’évaluation
À décider
Premier cas d’usage
Bitcoin à 24 heures
Décidé
Banc actuel
7 points de cours sur environ une semaine, seuil de 8 : la capacité prédictive n’est pas établie
Existant
10. Registre des pièges et risques du module
40 pièges propres au module, dont 5 critiques. La gravité suit celle du catalogue AQE : Critique (blocage), Élevée (alerte obligatoire), Moyenne (mention dans les limites).
Réf
Gr.
Catégorie
Piège
Pourquoi
Parade
AP-01
Critique
Donnée
Comportement ou performance simulée cité comme réel
Portefeuille fictif avec cours réels : l’étiquette peut se perdre dans un résumé, un export ou une réponse d’agent
Drapeau « simulé » dans les métadonnées, repris dans toute restitution
AP-02
Critique
Version
Rapport recalculé puis écrasé
L’historique change sans trace
Immuabilité, empreinte, nouvelle version
AP-03
Critique
Version
Auto-comparaison : rapport comparé à un rapport écrit cinq secondes plus tôt
Douze écarts faussement à zéro
Rapport de référence explicite ; règle « jour précédent »
AP-04
Critique
Promotion
Résultat établi sur 10 sujets promu en connaissance
« Établi » est pris pour « validé »
Porte de promotion, seuil de 30 sujets, validation humaine
AP-05
Critique
Donnée
Reconstitution d’un passé inventé (cours avant juillet, lignes et cash par décision, rang)
Le dernier livre ne se retourne pas
Registre « à collecter » ; valeur absente explicite
AP-06
Élevée
Statistique
Moyenne tirée par un seul sujet (68,1 % des trades)
73 ne décrit pas l’activité habituelle
Médiane et concentration stockées avec la moyenne
AP-07
Élevée
Statistique
Médiane de population lue comme évolution d’un sujet (129 → 5 alors que le sujet présent passe de 129 à 235)
Les sujets changent d’une fenêtre à l’autre
Toujours stocker les deux médianes et la paire de sujets présents
AP-08
Élevée
Statistique
Petits effectifs (4 sujets pour l’écart de durée, 7 pour les lots clos)
Variation forte ; aucune inférence
Effectif dans chaque résultat ; niveau Indicatif obligatoire sous seuil
AP-09
Élevée
Statistique
Lecture causale (« après un lot clos » ≠ cause ; effet de disposition non confirmé)
Une association n’est pas une cause
Champs lecture permise et lecture interdite
AP-10
Élevée
Statistique
Dénominateur contaminé par une fenêtre coupée (20 lots sur 214)
Un lot sans ses sept jours compterait comme un silence
Exclusion nommée (194 contre 214)
AP-11
Élevée
Statistique
Unités confondues (trade, sujet, couple, lot, portefeuille)
Les alignements de barres comparent des objets différents
Unité obligatoire par résultat
AP-12
Élevée
Statistique
Jour calendaire confondu avec heures écoulées
0 jour = plusieurs trades le même jour
Deux mesures séparées ; fuseau de Paris explicite
AP-13
Élevée
Donnée
Cours affiché au joueur confondu avec cours historique d’une API
Délai, ajustement, cote « écrasée sur place »
Stocker séparément prix du trade et cours de référence, avec source et horodatage
AP-14
Élevée
Donnée
Coût (quantité × prix moyen) lu comme valeur de marché
Le coût ne bouge pas avec le marché
Libellé « coût » ; valeur de marché seulement avec un cours daté
AP-15
Élevée
Donnée
Instantané lu comme historique du portefeuille
La dernière photo ne se retourne pas
Étiquette « instantané »
AP-16
Élevée
Donnée
Événements postérieurs à la copie mêlés (31 trades, 10 positions)
Deux dates mélangées
Copie figée, liste « dehors »
AP-17
Élevée
Donnée
Populations différentes entre résultats (10 sujets qui ont tradé, 19 portefeuilles, 20 sujets dans le banc de capital)
Le dénominateur change d’une partie à l’autre
Population explicite pour chaque résultat ; documenter l’écart 19 / 20
AP-18
Élevée
Version
Essais du même jour pris pour des publications
Les cinq rapports du 21 octobre
Statut « essai », exclus des comparaisons et de la promotion
AP-19
Élevée
Version
Gabarit ou définition de métrique qui change entre versions
La structure du rapport est en amélioration
structure_version et protocole versionné
AP-20
Élevée
Version
Paramètre modifié (fenêtre de 51 jours, de 7 jours) rendant deux rapports incomparables
Comparaison silencieusement fausse
Paramètres dans l’enregistrement ; comparaison refusée ou signalée
AP-21
Élevée
Stockage
Conserver seulement le texte du mail
Les graphiques sont aplatis et mélangés
JSON source de vérité ; texte et HTML dérivés
AP-22
Élevée
Stockage
Recherche sémantique sur des chiffres
Un embedding ne retrouve pas un chiffre exact
Chiffres retrouvés en SQL ; sémantique pour le texte seulement
AP-23
Moyenne
Stockage
Pause du projet gratuit et limite de 500 Mo
Mise en pause après une semaine d’inactivité
Vérifier l’activité hebdomadaire ; sauvegarde
AP-24
Moyenne
Stockage
HTML rendu différemment selon les messageries
Styles non pris en charge
HTML simple avec texte alternatif ; JSON conservé
AP-25
Élevée
Accès
Accès d’un agent aux tables du jeu
Contournement de la séparation
Les agents n’accèdent qu’à l’AKB
AP-26
Élevée
Accès
Clé de service exposée
Droits d’écriture complets
Variables d’environnement serveur ; RLS ; journal
AP-27
Élevée
Pipeline
Contrôle non défini (« contrôle du 22 octobre » d’origine inconnue)
Contrôle non reproductible
Contrôle de réconciliation formalisé et versionné
AP-28
Élevée
Pipeline
Études stockées et non relancées : valeurs périmées
Le rapport lit un calcul ancien
Date de calcul et version du code dans chaque étude ; test de fraîcheur
AP-29
Élevée
Pipeline
Un modèle de langage modifie un chiffre en rédigeant
La rédaction n’est pas le calcul
Chiffres injectés depuis le JSON ; contrôle de concordance texte ↔ JSON
AP-30
Élevée
Pipeline
Envoi automatique sans contrôle bloquant
Un rapport incohérent part quand même
Invariants vérifiés avant envoi (décision à prendre)
AP-31
Moyenne
Pipeline
Fuseau et changement d’heure
Heure de Paris avec heure d’été et d’hiver
Stockage en UTC, affichage à Paris
AP-32
Élevée
Restitution
Niveau de preuve perdu dans un résumé ou une réponse d’agent
Chaîne de résumés
Niveau repris obligatoirement dans toute restitution
AP-33
Élevée
Restitution
« Établi » lu comme confiance élevée
Le rapport l’interdit mais la lecture rapide l’ignore
Libellé « décrit cette copie »
AP-34
Élevée
Comportement
Classements, récompenses et défis influencent le comportement
Les comportements observés ne sont pas ceux d’investisseurs réels
Enregistrer les événements datés avant toute interprétation
AP-35
Élevée
Comportement
Échantillon non représentatif (étudiants, ambassadeurs)
Généralisation abusive
Composition documentée ; catégorie « utilisateurs d’Asset Play »
AP-36
Moyenne
Comportement
Joueurs qui optimisent le jeu plutôt que d’investir
Comportement non représentatif
Signaler dans les limites
AP-37
Élevée
Légal
Usage non vérifié des données (conditions, mineurs, correspondance joueur ↔ sujet, conservation)
Points non confirmés
Vérification avant tout élargissement d’usage (À vérifier)
AP-38
Moyenne
Prévision
Banc à égalité lu comme preuve de supériorité
Erreur médiane 0 pour trois références
Mention « égalité, pas une supériorité »
AP-39
Élevée
Données
Symbole Bitcoin repéré par un préfixe (« commence par BTC »)
Peut capter d’autres symboles
Table de correspondance d’actifs
AP-40
Moyenne
Données
Sujets sans trade dans les agrégats de portefeuilles
Un portefeuille peut exister sans trade de marché
Population explicite par résultat
11. Contrôles et tests d’acceptation
11.1 Invariants vérifiés sur le rapport AAI v3
Ces vérifications portent sur la cohérence interne du texte du rapport, pas sur l’exactitude des données sources.
N°
Vérification
Résultat attendu
Constat
I1
Somme des fenêtres : 129 + 98 + 278 + 225
= 730 trades
Cohérent
I2
Achats + ventes : 509 + 221
= 730
Cohérent
I3
Part du plus actif : 497 / 730
= 68,1 %
Cohérent
I4
Maximum / médiane : 497 / 9
≈ 55 fois
Cohérent
I5
Jours des fenêtres : 51 + 51 + 51 + 53
= 206 jours (30 mars au 21 octobre inclus)
Cohérent
I6
Couples : 146 + 17 ; couples complets : 77 + 69
= 163 ; = 146
Cohérent
I7
Lots clos : fenêtre entière + coupée : 194 + 20
= 214
Cohérent
I8
Sens des lots clos : 81 + 121 + 12
= 214
Cohérent
I9
Part suivie : 74 / 194
= 38,1 %
Cohérent
I10
Niveaux : 7 + 4 + 7
= 18 lignes ; 39 %, 22 %, 39 %
Cohérent
I11
Portefeuilles : 10 tout cash + 7 entre-deux + 2 sans cash
= 19
Cohérent (arrondis à 100 %)
I12
Bitcoin : 33 + 16 ; 28 / 49 ; 49 / 730
= 49 ; 57,1 % ; 6,7 %
Cohérent
I13
Trades du 20 au 21 octobre : 722 + 8
= 730
Cohérent
I14
Présence 03 → 04 : 3 présents + 4 absents ; 3 présents + 3 nouveaux
= 7 sujets ; = 6 sujets
Cohérent
I15
Cours antérieurs : 4 achats + 19 ventes
= 23
Cohérent
I16
Banc de capital : 24 septembre au 21 octobre
= 28 jours
Cohérent
I17
Population du banc de capital (20 sujets) comparée aux 19 portefeuilles et aux 10 sujets qui ont tradé
Différence non expliquée dans le texte
À documenter
11.2 Contrôles d’entrée de l’AKB
N°
Contrôle
Code en cas d’échec
CK-01
Le JSON respecte le schéma de la version de structure
PRECONDITION_FAILED
CK-02
L’empreinte est calculée ; un doublon identique n’est pas recréé
Idempotence
CK-03
Chaque résultat a un niveau, une unité, un effectif et une lecture permise
INPUT_INVALID
CK-04
Un résultat Non établi a une cause et un élément à collecter
INPUT_INVALID
CK-05
Les invariants de somme sont respectés (fenêtres, couples, lots, niveaux)
PRECONDITION_FAILED
CK-06
Une médiane collective n’est publiée qu’avec au moins 30 sujets
INSUFFICIENT_DATA
CK-07
Le rapport de référence existe, est publié et antérieur
PRECONDITION_FAILED
CK-08
L’heure de la copie est antérieure à la création du rapport
PRECONDITION_FAILED
CK-09
Les chiffres du texte concordent avec le JSON
PRECONDITION_FAILED
CK-10
Aucune modification d’un rapport publié
OUT_OF_DOMAIN
CK-11
Le protocole est présent ; les différences avec la référence sont déclarées
AMBIGUOUS_INPUT
CK-12
Les études ont une date de calcul récente par rapport à la copie
PRECONDITION_FAILED
11.3 Tests d’acceptation
N°
Scénario
Résultat attendu
T1
Ingestion du rapport AAI v3 (cas de référence)
Accepté ; 18 résultats ; 12 parties ; statut essai
T2
Ré-ingestion identique
Aucun doublon
T3
Modification d’un chiffre d’un rapport publié
Refus ; nouvelle version exigée
T4
Rapport sans rapport de référence (premier rapport)
Accepté avec avertissement ; pour les suivants : refus
T5
Rapport essai dans une comparaison
Exclu automatiquement
T6
Médiane collective avec moins de 30 sujets
Niveau forcé à Non établi
T7
Promotion d’un résultat établi sur 10 sujets
Refus avec conditions manquantes
T8
Somme des fenêtres différente du total
Refus ; PRECONDITION_FAILED
T9
Restitution d’un résultat Indicatif par un agent
Niveau et lecture interdite repris
T10
Recherche « médiane de trades par sujet au 21 octobre »
9, avec niveau, effectif et source
T11
Texte avec un chiffre différent du JSON
Blocage
T12
Heure de la copie postérieure à l’envoi
Refus
12. Décisions, propositions et points à vérifier
12.1 Décisions de l’utilisateur
N°
Décision
Statut
Origine
D-01
Asset Play et Asset IA sont distincts
Décidé
Réponse 40.1
D-02
Rapport hebdomadaire envoyé le dimanche, automatisé
Décidé
Réponse 7
D-03
Les rapports restent dans leur forme actuelle
Décidé
Message de l’utilisateur
D-04
Structure en 12 parties conservée comme référence
Décidé
Réponse 6
D-05
Aucun résultat d’Asset Play ne devient connaissance sans qualification
Décidé
Réponse 13
D-06
Calcul déterministe des métriques
Décidé
Réponses 5, 27, 40.6
D-07
Pas de contrainte de prix sur les modèles pour concevoir l’architecture
Décidé
Réponse 10
D-08
Supabase reste sur le gratuit
Décidé
Réponse 10
D-09
Enregistrer avec dates classements, récompenses et défis
Décidé
Réponse 8
D-10
Le rapport peut passer en HTML
Décidé
Message de l’utilisateur
D-11
Les rapports du 21 octobre sont des essais de création
Décidé
Message de l’utilisateur
D-12
Validation humaine du Core Knowledge en V1
Décidé
Réponse 22
12.2 Propositions de cette analyse
N°
Proposition
Statut
P-01
JSON source de vérité ; texte et HTML dérivés
Proposé
P-02
Rapport publié immuable ; correction par nouvelle version
Proposé
P-03
Rapport de référence explicite
Proposé
P-04
Statut « essai » exclu des comparaisons et de la promotion
Proposé
P-05
Trois axes de statut séparés
Proposé
P-06
Stockage des résultats agrégés et du protocole, pas des tables de trades
Proposé
P-07
Registre « à collecter »
Proposé
P-08
Porte de promotion (30 sujets, protocole constant sur au moins 4 rapports, validation humaine)
Proposé
P-09
Projet Supabase séparé pour l’AKB
Proposé
P-10
Invariants bloquants avant envoi
Proposé
P-11
Contrôle de réconciliation formalisé
Proposé
P-12
Famille AQE pour le comportement des investisseurs (sous-section F4.13)
Proposé
P-13
Schéma d’identifiants
Proposé
P-14
Rendu HTML avec texte alternatif
Proposé
P-15
Table de correspondance d’actifs (Bitcoin et dérivés de symbole)
Proposé
12.3 À vérifier
N°
Point
Où chercher
V-01
Nature, auteur et code du « contrôle du 22 octobre »
Historique du dépôt, scripts, journaux autour du 22 octobre
V-02
Mécanisme de production de la copie (script ?) et propriétaire de la correspondance joueur ↔ sujet
Code et configuration
V-03
Fournisseur exact des cours affichés, délai, licence
Configuration et documentation du fournisseur
V-04
Historique de cours conservé par le fournisseur ou par le backend
Fournisseur ; tables de cours
V-05
Plan, région et extensions du Supabase actuel (pgvector)
Tableau de bord
V-06
Les chiffres sont-ils exclusivement calculés par du code ? Un modèle de langage rédige-t-il ?
Pipeline de rapport
V-07
Conditions d’utilisation, présence de mineurs, durée de conservation
Documents applicables
V-08
Définition du banc de capital (variable, trois références) ; 20 sujets contre 19 portefeuilles
Code du banc
V-09
Origine de la règle « égalité : on garde »
Code ou décision de conception
V-10
Emplacement et format des études stockées
Base ou fichiers
V-11
Planificateur de l’envoi du dimanche
Configuration
V-12
Convention de quantile et arrondis utilisés par le rapport
Code des études
13. Plan de réalisation
Ordre proposé. La colonne « Prérequis » donne les étapes à terminer avant celle-ci.
Étape
Nom
Contenu
Critère de sortie
Prérequis
0
Audit du pipeline
Lister études, tables, scripts, planificateur, copie, contrôle du 22 octobre
Carte du pipeline ; V-01 à V-12 traités
—
1
Contrat de données
Schéma JSON du rapport (12 parties, 18 résultats, protocole)
AAI v3 converti en JSON valide (cas de référence)
0
2
Stockage de l’AKB
Tables du module, dépôt immuable, empreinte ; projet Supabase
Tests T1 à T3
1
3
Ingestion automatique
Dépôt du JSON et du rendu après la génération du dimanche, idempotent
Un rapport hebdomadaire archivé sans action manuelle
2
4
Contrôles d’entrée
Invariants, schéma, codes d’erreur typés, blocage avant envoi
Tests T8, T11, T12
3
5
Rendu
HTML et texte alternatif générés depuis le JSON, niveaux repris
Concordance texte ↔ JSON
1
6
Indexation et recherche
Filtres SQL, métadonnées, sémantique optionnelle sur le texte
Test T10
3
7
Références et comparaisons
Rapport de référence, statut essai, comparabilité des protocoles
Tests T4 et T5
3
8
Registre à collecter
Capture datée des cours, lignes et cash, rangs, récompenses, défis
Premières données datées
0
9
Porte de promotion
Calcul d’éligibilité, lien vers Core Knowledge
Test T7
7
10
Intégration AQE et Validation & Control
Rattachement des calculs aux méthodes AQE ; contrôles inter-modules
Calculs référencés avec method_id
4, 9
Suite du travail
	•	Module 2, Research Library : où chercher les études, comment les stocker, licences, indexation, gestion des contradictions.
	•	Modules 3 et 4 : Core Knowledge, puis Governance & Indexing.
	•	Relation AQE ↔ AKB : interfaces, identifiants partagés, statuts.
