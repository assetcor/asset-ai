# AKB Module 3 — Core Knowledge

Extrait texte du document Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`. V-KN tranchés : 01, 02, 03, 06 (ADR).

ASSET IA · AKB
Module 3 : Core Knowledge
Analyse de réalisation : de l'étude à la connaissance validée, et son maintien dans le temps
Rubrique
Détail
Statut
Analyse de conception v0.1, avant implémentation
Date
2 novembre 2026
Contenu
13 types de fiches, structure d’une fiche, statuts et validation proportionnée, chaîne de production, revalidation, schéma SQL proposé, rapprochement avec l’AQE, 42 pièges (dont 9 critiques), 18 contrôles, 16 tests, 13 étapes
Convention des statuts
Décidé, Existant, Proposé, À vérifier (section 1.1)
Avertissement
Ce document décrit une conception. Les exemples de fiches sont illustratifs : leurs statuts et dates ne sont pas des validations réelles. L’amorçage depuis le catalogue AQE ne valide aucune fiche.
Table des matières
Word propose de mettre à jour les champs à l’ouverture : répondre « Oui » pour recalculer les numéros de page.

1. Synthèse	3
1.1 Objet du module et conventions	3
1.2 Décisions de conception	3
1.3 Ce que fixent vos réponses de cadrage	4
1.4 Sources de cette analyse	4
2. Contexte et périmètre	5
2.1 Ce que le Core Knowledge ne fait pas	5
2.2 Comparaison avec les modules voisins	5
2.3 Illustration : l’élasticité-prix de la demande	5
3. Taxonomie des connaissances	6
3.1 Treize types de fiches	6
3.2 Nature épistémique	6
3.3 Compatibilité entre types et natures	7
4. Structure d’une fiche	8
4.1 Les cinq blocs	8
4.2 Champs communs	8
4.3 Champs propres à certains types	9
4.4 Exemples de fiches	10
5. Statuts, qualification et validation	12
5.1 Statuts	12
5.2 Transitions autorisées	12
5.3 Validation proportionnée	13
5.4 Les sept critères de validation	13
5.5 Grille de solidité des preuves	13
5.6 Lecture d’un statut « Validated »	14
6. Chaîne de production : de l’étude à la connaissance	15
7. Actualité et revalidation	16
7.1 Classes d’actualité	16
7.2 Déclencheurs de revalidation	16
8. Modèle de données	17
8.1 Les objets	17
8.2 Types de relations entre fiches	17
8.3 Schéma SQL proposé	17
9. Récupération et usage	20
9.1 Règles de récupération	20
9.2 Messages entre agents et Core Knowledge	20
10. Relations avec les autres composants	21
11. Rapprochement avec l’AQE et amorçage	22
11.1 Principe proposé	22
11.2 Correspondance entre la fiche AQE et la fiche de connaissance	22
11.3 Amorçage depuis le catalogue AQE	22
12. Registre des pièges et risques du module	24
13. Contrôles, tests et mesures	26
13.1 Contrôles	26
13.2 Tests d’acceptation	26
13.3 Mesures	27
14. Propositions et points à vérifier	28
14.1 Propositions de cette analyse	28
14.2 À vérifier ou à décider	28
15. Plan de réalisation	29
Suite du travail	29
Annexe — Glossaire	30

1. Synthèse
1.1 Objet du module et conventions
	•	Le Core Knowledge organise les connaissances réutilisables d’Asset IA : concepts, méthodes, formules, résultats qualifiés, règles et paramètres datés.
	•	Il ne recopie pas les études : il en extrait, structure et documente ce qui peut servir durablement, et renvoie vers les preuves.
	•	Chaque fiche doit se comprendre sans le rapport où elle a été découverte, avec sa portée, ses limites et son statut.
	•	Il ne remplace ni l’AQE (qui exécute), ni la Research Library (qui conserve les études), ni le module 1 (rapports d’Asset Play).
	•	Une fiche « Validated » signifie qu’elle a passé un processus de validation défini, dans un périmètre donné. Elle n’est pas vraie dans toutes les circonstances.

Statut
Signification
Décidé
Exprimé par le porteur du projet dans ses réponses.
Existant
Constaté dans un document fourni ou confirmé comme déjà en place.
Proposé
Proposition de conception de cette analyse, à valider.
À vérifier
Fait inconnu ou non confirmé : à contrôler avant de coder.
1.2 Décisions de conception
N°
Décision
Statut
Origine
D1
Le Core Knowledge conserve des connaissances structurées et réutilisables ; les études complètes et les preuves détaillées restent dans la Research Library ou leur source
Décidé
Rapport AKB V1, principe central 7
D2
Quatre catégories distinguées : observation, hypothèse, résultat validé, connaissance réutilisable
Décidé
Réponse 13
D3
Les résultats comportementaux d’Asset Play et les connaissances économiques générales restent deux catégories identifiables
Décidé
Réponse 13
D4
Statuts de la V1 : Candidate, Under review, Validated, Contested, Deprecated (à définir précisément avant implémentation)
Décidé
Rapport AKB V1, section 7.6
D5
Validation humaine des connaissances importantes en V1 ; un agent extrait, structure, compare et propose, sans pouvoir valider librement
Décidé
Réponse 22
D6
Sept critères de validation : provenance, qualité de la source, cohérence, reproductibilité, limites explicites, date de validité, séparation faits, interprétations, hypothèses
Décidé
Réponse 22
D7
Un rapport n’est jamais transformé automatiquement en connaissance de référence
Décidé
Rapport AKB V1, section 7.7
D8
Une validation automatique n’est pas une vérification humaine indépendante
Décidé
Réponse 22
D9
Deux axes séparés : la nature épistémique (observation, hypothèse, résultat, connaissance) et le statut de cycle de vie
Proposé
Éviter de les confondre
D10
Treize types de fiches, chacun avec ses champs obligatoires, son niveau de validation et sa fréquence de revalidation
Proposé
Une définition n’a pas les mêmes besoins qu’un résultat empirique
D11
Validation proportionnée en quatre niveaux : léger, standard, fort, critique
Proposé
Rapport AKB V1 : validation proportionnée
D12
Une grille de solidité des preuves en quatre grades, sans pourcentage de confiance en V1
Proposé
Le rapport AKB prévoit un niveau de confiance seulement si une méthode appropriée existe
D13
Statut supplémentaire « Rejected » pour conserver les candidates refusées avec leur motif
Proposé
Éviter de les proposer à nouveau sans le savoir
D14
Aucune suppression : une fiche utilisée est dépréciée avec renvoi vers son remplaçant
Proposé
Une ancienne conclusion ne disparaît pas silencieusement
D15
Clé canonique stable par fiche, alias bilingues et version épinglée dans toute référence
Proposé
Récupérer par clé plutôt que par similarité
D16
Déclencheurs de revalidation automatiques (contradiction, rétractation, expiration, changement de dépendance)
Proposé
Une date de vérification ne prouve pas l’exactitude
D17
La documentation des méthodes AQE vit dans le Core Knowledge ; l’AQE en porte l’implémentation et la référence par clé et version
Proposé
Une seule source de vérité ; à valider dans l’étude de la relation AQE ↔ AKB
D18
Le catalogue AQE est importé comme Candidate (non validé), par vagues, jamais en masse comme validé
Proposé
Plus de 200 sous-domaines et environ 100 formules à valider
1.3 Ce que fixent vos réponses de cadrage
Question
Réponse retenue
Qui valide ?
Un humain pour les connaissances importantes en V1 ; les agents automatisent les contrôles simples
Quels critères ?
Provenance, qualité de la source, cohérence, reproductibilité, limites, date de validité, séparation fait, interprétation, hypothèse
Que devient un résultat comportemental ?
Il peut alimenter Asset IA, mais n’est jamais une connaissance générale automatique ; catégorie séparée
Qui produit ?
Agents et modèles alimentent ; l’AKB organise, relie, versionne et rend accessible
Qu’est-ce qu’un agent peut faire ?
Extraire, structurer, comparer et proposer ; pas transformer une hypothèse en connaissance validée
Premier niveau d’ambition ?
Progressif : structure de l’AKB, quelques sources fiables, traçabilité, validation, premier rapport, évaluation
1.4 Sources de cette analyse
Document
Apport
Rapport de cadrage fonctionnel AKB V1, section 7
Rôle, types de connaissances, structure d’une fiche, statuts proposés, ce qui n’entre pas automatiquement
Réponses de cadrage (13, 22, 40)
Observation, hypothèse, résultat validé, connaissance réutilisable ; critères et responsable de validation ; principes tranchés
Rapport de décision — Architecture IA retenue
Règles de qualité : une étude terminée n’est pas une connaissance validée ; une seconde lecture par un modèle n’est pas une preuve indépendante
Catalogue de référence AQE
Fiches de méthodes, constantes datées, registre de pièges, enveloppe de résultat
Analyses des modules 1 et 2
Niveaux de preuve d’Asset Play, statuts d’étude, relations et divergences

2. Contexte et périmètre
2.1 Ce que le Core Knowledge ne fait pas
Limite
Exemple
Conséquence
Pas de copie d’études
Une étude, un article, un rapport
La fiche renvoie vers la Library avec la version du document
Pas de calcul
Appliquer une formule, estimer une élasticité
L’AQE exécute ; la fiche documente la méthode
Pas de vérité universelle
« Validated » ne veut pas dire « vrai partout »
Portée, période, juridiction et limites toujours affichées
Pas de rapport brut
Rapports d’Asset Play
Module 1 ; seule une observation qualifiée peut devenir une fiche comportementale
Pas de séries de données
PIB, taux, prix
Source Data ; la fiche cite le jeu de données
2.2 Comparaison avec les modules voisins

Asset Play Reports
Research Library
Core Knowledge
Contenu
Rapports et résultats comportementaux d’Asset Play
Études complètes, internes et externes
Connaissances structurées, réutilisables et documentées
Unité
Rapport, résultat avec niveau de preuve
Document, version, passage, étude interne
Fiche de connaissance, version
Question
Que se passe-t-il chez les joueurs ?
Que dit-on sur ce sujet, et sur quelles preuves ?
Que peut-on réutiliser, dans quel périmètre ?
Statut propre
Établi, Indicatif, Non établi
Vérification du document, statut de l’étude
Candidate à Deprecated
Immuabilité
Rapport publié immuable
Version de document immuable
Version de fiche immuable ; statut modifiable par décision
Risque central
Simulation lue comme réalité
Source retrouvée prise pour fiable
Validation décorative ou périmètre perdu
2.3 Illustration : l’élasticité-prix de la demande
Composant
Ce qu’il conserve ou fait
Research Library
L’étude interne complète, avec ses données, sa méthode et ses résultats
Core Knowledge
Une fiche : définition, formule, interprétation, conditions d’application, limites, références vers les études
AQE
Exécute le calcul quand les données existent ; sa méthode est documentée par la fiche
Séparation
Le calcul, la connaissance documentée et les preuves restent trois choses distinctes
3. Taxonomie des connaissances
3.1 Treize types de fiches
Code
Type
Définition
Exemple
Validation
Actualité
Source typique
K01
Définition ou concept
Énoncé précis d’un terme, de ses variantes et de ses conventions
Élasticité-prix de la demande
Léger
Stable
Manuels, institutions
K02
Relation théorique documentée
Relation attribuée à une théorie, avec ses hypothèses
Équation de Fisher
Standard
Stable
Manuels, articles
K03
Méthode d’analyse documentée
Procédure pour répondre à une question, avec conditions d’usage et alternatives
DCF des flux disponibles ; estimation d’une élasticité
Standard
Semi-stable
Fiche AQE, articles
K04
Formule ou règle de calcul
Expression avec conventions, unités et cas limites
Perpétuité croissante (Gordon)
Standard avec cas de test
Stable
Fiche AQE
K05
Limite connue ou piège
Condition où une méthode ou un indicateur est invalide
Régression prix-quantité sur points d’équilibre
Standard
Stable
Registre de pièges AQE
K06
Résultat empirique
Résultat chiffré d’une étude avec son périmètre
Effet estimé d’une variable sur une autre, pays, période
Fort
Semi-stable
Études, documents
K07
Conclusion de synthèse
Conclusion issue de plusieurs études, divergences comprises
Synthèse de plusieurs travaux sur un même effet
Fort
Semi-stable
Plusieurs études
K08
Paramètre ou constante daté
Valeur réglementaire, seuil ou convention avec juridiction et date
Seuil de concentration d’une autorité
Critique
Volatile
Textes officiels
K09
Règle opérationnelle d’Asset IA
Règle de fonctionnement du système
« Un agent ne cite jamais un chiffre hors enveloppe »
Critique
Selon décision
Décisions de conception
K10
Documentation de composant
Description d’un composant d’Asset IA
Enveloppe de résultat de l’AQE
Standard
Semi-stable
Documents du projet
K11
Connaissance sectorielle structurée
Faits structurés d’un secteur : structure, indicateurs, définitions
Indicateurs d’un secteur
Standard à fort
Semi-stable à volatile
Institutions, études
K12
Observation comportementale d’Asset Play
Résultat sur les joueurs d’Asset Play, jamais général
Fréquence de trading observée sur une copie
Fort pour toute promotion
Daté
Module 1
K13
Hypothèse documentée
Explication possible liée à des observations, non validée
Explication proposée d’un comportement observé
Revue avant toute citation
Daté
Investigation, humain
3.2 Nature épistémique
Reprise de vos quatre catégories. La nature dit comment une fiche est établie ; le statut dit où elle en est dans son cycle de vie.
Nature
Définition
Statuts possibles
Exemple
Observation
Ce qui a été constaté sur un périmètre donné
Candidate, Under review, Validated (au sens « bien observé »)
Résultat établi sur la copie du 21 octobre
Hypothèse
Explication possible d’une observation
Candidate ou Under review ; jamais présentée comme un fait
Les gains seraient gardés plus longtemps parce que…
Résultat
Conclusion passée par les contrôles nécessaires
Validated dans son périmètre
Effet estimé sur un périmètre précis
Connaissance réutilisable
Résultat suffisamment documenté pour être mobilisé dans une autre étude
Validated
Fiche de méthode, définition, synthèse validée
3.3 Compatibilité entre types et natures
Types
Natures autorisées
Remarque
K01 à K05, K08 à K10
connaissance_reutilisable
Une définition, une méthode, une règle ou un paramètre validé est une connaissance réutilisable
K06 Résultat empirique
observation, resultat
Un résultat n’est pas une connaissance générale tant qu’il n’est pas confirmé ailleurs
K07 Synthèse, K11 Sectoriel
resultat, connaissance_reutilisable
Dépend du grade de solidité des preuves
K12 Observation comportementale
observation
Jamais générale en V1
K13 Hypothèse documentée
hypothese
Ne peut pas être Validated en tant que fait
4. Structure d’une fiche
4.1 Les cinq blocs
Bloc
Contenu
Identité
Identifiant, clé canonique, titre FR et EN, type, nature, catégorie, domaine, description
Contenu
Énoncé, explication, contexte d’application, conditions de pertinence ; faits, interprétations et hypothèses dans des champs distincts
Justification
Sources associées (documents et passages), études internes, méthodes ou calculs utilisés, éléments qui soutiennent ou contredisent
Qualification
Statut, niveau de validation, grade de solidité, limites, incertitudes, date de dernière vérification, date d’expiration
Historique
Dates de création, version, modifications, motif de révision, relecteurs
4.2 Champs communs
Champ
Type
Obligatoire
Remarque
item_id, canonical_key
Texte
Oui
Identifiant et clé stable (par exemple ck.demande.elasticite_prix)
item_type
Valeur fermée
Oui
K01 à K13
nature
Valeur fermée
Oui
observation, hypothese, resultat, connaissance_reutilisable
status
Valeur fermée
Oui
candidate, under_review, validated, contested, deprecated, rejected
title_fr, title_en
Texte
Oui
Les deux langues ; langue canonique à décider
statement
Texte
Oui
Énoncé autonome, compréhensible sans le rapport d’origine
explanation
Texte
Non
Explication ; interprétations marquées comme telles
application_context, conditions_of_relevance
Texte
Oui selon le type
Dans quel cas la fiche s’applique
scope
Objet
Oui pour K06, K07, K08, K11, K12
Pays, période, population, données, juridiction
limits, uncertainties
Texte
Oui sauf K01
Limites et incertitudes explicites
evidence_grade
Entier 1 à 4
Oui pour K06, K07
Grille de solidité (section 5.5)
validation_level
Valeur fermée
Oui
leger, standard, fort, critique
valid_from, expires_on, last_verified_on
Dates
Oui (expiration pour K08, K11)
Date de validité et de dernière vérification
evidence
Liste de liens
Oui
Documents, passages, études, méthodes AQE, avec versions
version_label, change_reason
Texte
Oui
Version et motif de la modification
created_by, reviewed_by
Texte
Oui
Auteur et relecteur (différents)
4.3 Champs propres à certains types
K03 Méthode d’analyse (issue de la fiche AQE)
Champ
Type
Obligatoire
Remarque
question
Texte
Oui
Question à laquelle la méthode répond
inputs
Liste
Oui
Variables, types, unités, périodicité, bornes
formula
Texte
Oui
Formule ou algorithme, avec conventions
testable_assumptions
Liste
Oui
Hypothèses testables et test associé
when_to_use, when_not_to_use
Listes
Oui
Contextes adaptés et exclusions
alternatives
Liste de clés
Oui
Méthodes de repli et condition de bascule
checks, golden_tests
Listes
Oui
Contrôles et cas de référence
output_schema
Objet
Oui
Forme de la sortie (enveloppe de résultat)
K06 Résultat empirique et K07 Synthèse
Champ
Type
Obligatoire
Remarque
effect, unit
Texte
Oui
Effet estimé et unité
sample
Objet
Oui
Taille, composition, période
identification
Texte
Oui
Stratégie d’identification (causal ou prédictif)
uncertainty
Objet
Oui
Intervalle ou incertitude
divergences
Liste
Oui
Divergences avec d’autres travaux
scope_not_covered
Texte
Oui
Ce que la fiche ne permet pas de dire
K08 Paramètre ou constante daté
Champ
Type
Obligatoire
Remarque
value, unit
Texte
Oui
Valeur et unité
jurisdiction
Texte
Oui
Juridiction ou texte applicable
effective_from, effective_to
Dates
Oui
Dates d’effet
source_primary
Lien
Oui
Source primaire consultée
next_review_on
Date
Oui
Prochaine revérification
K12 Observation comportementale d’Asset Play
Champ
Type
Obligatoire
Remarque
protocol_id, report_id
Texte
Oui
Rapport et protocole d’origine
n_subjects
Entier
Oui
Effectif concerné
level
Valeur fermée
Oui
etabli, indicatif (niveau du rapport)
allowed_reading, forbidden_reading
Texte
Oui
Lecture permise et interdite
generalizable
Booléen
Oui
Toujours faux en V1
4.4 Exemples de fiches
Méthode : élasticité-prix de la demande
{
  "canonical_key": "ck.demande.elasticite_prix", "item_type": "methode",
  "nature": "connaissance_reutilisable", "status": "validated",
  "version_label": "1.0", "validation_level": "standard",
  "title_fr": "Élasticité-prix de la demande",
  "title_en": "Price elasticity of demand",
  "statement": "Variation relative de la quantité demandée pour une variation relative du prix.",
  "type_payload": {
    "formula": "epsilon = (dQ/Q) / (dP/P)",
    "when_not_to_use": ["regression prix-quantite sur points d'equilibre sans identification"],
    "alternatives": ["ck.estimation.instrument", "ck.estimation.panel_effets_fixes"]
  },
  "limits": "Une elasticite constante sur une large plage de prix est une hypothese.",
  "evidence": [{ "kind": "methode_aqe", "target": "F13.2", "role": "calcul" }],
  "expires_on": "2027-10-30", "last_verified_on": "2026-10-30"
}
// Exemple illustratif : statut et dates fictifs.
Paramètre daté : seuil de concentration (États-Unis)
{
  "canonical_key": "ck.concurrence.hhi_seuils_us", "item_type": "parametre_date",
  "nature": "connaissance_reutilisable", "status": "validated", "validation_level": "critique",
  "statement": "Presomption si HHI apres fusion superieur a 1 800 et variation superieure a 100.",
  "scope": { "jurisdiction": "Etats-Unis", "text": "Lignes directrices DOJ/FTC du 18 decembre 2023" },
  "type_payload": { "value": 1800, "delta": 100, "unit": "points HHI" },
  "valid_from": "2023-12-18", "last_verified_on": "2026-10-26", "expires_on": "2027-01-26",
  "limits": "Statut juridique a reverifier ; autres juridictions non couvertes.",
  "evidence": [{ "kind": "document", "target": "texte officiel", "role": "soutient" }]
}
// Valeur issue du catalogue AQE (verifiee en ligne le 26 octobre 2026) ; statut illustratif.
Résultat empirique : structure seulement
{
  "canonical_key": "ck.exemple.effet_hausse_taux_investissement",
  "item_type": "resultat_empirique", "nature": "resultat", "status": "candidate",
  "scope": { "countries": ["..."], "period": "...", "data": "..." },
  "type_payload": { "effect": "...", "sample": {}, "identification": "...",
                     "divergences": [], "scope_not_covered": "..." },
  "evidence_grade": 2, "validation_level": "fort",
  "limits": "Dependance au pays, a la periode et a la situation economique."
}
// Structure seulement : EXEMPLE FICTIF, aucune valeur de recherche n'est affirmee.
5. Statuts, qualification et validation
5.1 Statuts
Les cinq statuts de la V1 sont à définir précisément avant l’implémentation (rapport AKB V1). Définitions proposées, avec un sixième statut « Rejected ».
Statut
Définition
Critères d’entrée
Qui décide
Consultable par défaut ?
Usage autorisé
Candidate
Fiche proposée pour intégration
Fiche complète pour son type ; liens de preuve résolus ; contrôles automatiques passés
Agent ou humain propose ; système contrôle
Non, sauf demande explicite avec avertissement
Ne peut jamais être citée comme un fait
Under review
Fiche en cours d’examen
Relecteur désigné, différent du proposant
Humain
Non, sauf demande avec avertissement
Citée seulement comme « en cours d’examen »
Validated
Fiche ayant satisfait aux critères de son niveau
Décision humaine datée ; checklist remplie ; périmètre et limites explicites
Humain
Oui, dans son périmètre
Mobilisable ; son statut, sa version et sa date de vérification sont affichés
Contested
Fiche faisant l’objet de contradictions significatives
Relation « contredit » non résolue, ou revue demandée
Humain ou déclencheur
Oui, avec avertissement et divergences
Citée avec les contradictions
Deprecated
Fiche ne devant plus servir de référence courante
Remplacement ou invalidation motivée
Humain
Non, sauf historique
Conservée ; renvoi vers le remplaçant ou le motif
Rejected
Candidate refusée (statut proposé)
Décision humaine motivée
Humain
Non
Conservée pour éviter une nouvelle proposition inutile
5.2 Transitions autorisées
De
Vers
Condition
Candidate
Under review
Contrôles automatiques passés ; relecteur désigné
Candidate
Rejected
Fiche incomplète non corrigée ou hors périmètre
Under review
Validated
Checklist complète ; décision humaine datée
Under review
Candidate
Compléments demandés au proposant
Under review
Rejected
Critères non satisfaits
Validated
Contested
Contradiction significative ou source rétractée
Validated
Under review
Expiration, dépendance modifiée, changement de méthode
Validated
Deprecated
Remplacement ou invalidation
Contested
Validated
Contradiction résolue et documentée
Contested
Deprecated
Contradiction confirmée
Deprecated
—
État final ; aucune réactivation sans nouvelle fiche
5.3 Validation proportionnée
Niveau
Types concernés
Contrôles
Sources minimales
Revalidation (proposée)
Léger
Définitions, concepts stables, glossaire
Source identifiable ; énoncé autonome ; relecture humaine
1 source fiable
24 mois
Standard
Relations, méthodes, formules, limites, composants
Sources et limites ; reproductibilité (cas de test) ; dépendances résolues
2 sources, dont une primaire ou une fiche AQE avec tests
12 mois
Fort
Résultats empiriques, synthèses, connaissance sectorielle, observations comportementales
Périmètre explicite ; au moins 2 sources indépendantes ou une réplication ; divergences traitées ; incertitude documentée
Sources indépendantes
6 à 12 mois
Critique
Paramètres réglementaires, règles opérationnelles
Source primaire datée ; validation humaine ; date d’effet et d’expiration
Source primaire
1 à 3 mois pour les paramètres volatils
5.4 Les sept critères de validation
Critère
Contrôle automatique
Contrôle humain
Preuve conservée
1. Provenance identifiable
Chaque lien de preuve se résout vers un document, une version, un passage ou une étude
Vérifier que la preuve soutient bien l’énoncé
Liens de preuve avec version
2. Qualité et pertinence de la source
Niveau de source (T1 à T5), état de rétractation
Juger la pertinence pour l’énoncé
Niveau et statut de la source
3. Cohérence logique, pas de contradiction majeure non résolue
Détection de relations « contredit » et de divergences
Arbitrer, expliquer ou ouvrir une contestation
Relations et divergences
4. Reproductibilité des calculs
Rejouer les cas de référence, comparer à l’enveloppe AQE
Examiner la méthode et ses hypothèses
Résultats des tests, enveloppes
5. Limites, incertitudes, conditions d’application
Champs obligatoires non vides
Juger si les limites sont suffisantes
Champs limites et portée
6. Date de validité et besoin de mise à jour
Dates et date d’expiration présentes
Fixer la fréquence de revalidation
Dates et prochaine revue
7. Séparation faits, interprétations, hypothèses
Champs distincts renseignés
Vérifier qu’aucune interprétation n’est présentée comme un fait
Champs séparés
5.5 Grille de solidité des preuves
Le rapport AKB prévoit un niveau de confiance seulement si une méthode appropriée existe. En V1, aucun pourcentage n’est proposé : seulement quatre grades décrits.
Grade
Définition
Caractéristique
Conséquence
Grade 1
Source unique, non répliquée
Observation ou résultat isolé
Hypothèse ou observation seulement
Grade 2
Plusieurs sources non indépendantes (mêmes données ou mêmes auteurs)
Concordance apparente
Ne compte pas comme confirmation indépendante
Grade 3
Plusieurs sources indépendantes concordantes
Concordance sur des périmètres comparables
Peut soutenir un résultat validé
Grade 4
Réplication, ou synthèse documentée avec divergences expliquées
Concordance et traitement explicite des désaccords
Peut soutenir une connaissance réutilisable
5.6 Lecture d’un statut « Validated »
Ce que « Validated » veut dire
La fiche a passé le processus de validation de son niveau, dans son périmètre, à la date indiquée.
Elle n’est pas vraie dans toutes les circonstances. La date de dernière vérification dit quand elle a été examinée, pas qu’elle est toujours exacte.
6. Chaîne de production : de l’étude à la connaissance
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
Repérage d’un candidat
Étude interne, document, rapport, discussion
Un agent ou un humain repère un contenu réutilisable
Intention de fiche
Asset Investigation, humain
Modèle de langage et humain
Contenu non automatiquement promu
À construire
2
Rédaction de la fiche candidate
Contenu repéré
Fiche selon le type ; énoncé autonome ; portée et limites
Fiche candidate
Agent
Modèle de langage sous schéma
Sortie validée par le schéma du type
À construire
3
Liens de preuve
Fiche
Rattachement aux documents, passages, études, enveloppes AQE avec versions
Preuves liées
Agent, Library
Déterministe
Chaque lien se résout
À construire
4
Contrôles automatiques
Fiche et preuves
Complétude, doublons, dépendances, périmètre, indépendance des sources, citations
Rapport de contrôle
Validation & Control
Déterministe
Codes d’erreur typés
À construire
5
Mise en file de revue
Fiche contrôlée
Priorité selon type, importance, âge
File de revue
Core Knowledge
Déterministe
—
À construire
6
Revue humaine
Fiche, preuves, contrôles
Checklist des sept critères ; avis divergent consigné
Décision motivée
Utilisateur ou relecteur
Humain
Relecteur différent du proposant
À construire
7
Décision
Revue
Valider, rejeter, demander des compléments
Statut
Utilisateur
Humain
Décision datée et journalisée
À construire
8
Publication
Fiche validée
Version 1.0, dates, expiration, index
Fiche consultable
Core Knowledge, Governance & Indexing
Déterministe
Version épinglée
À construire
9
Surveillance
Événements
Déclencheurs de revalidation
Alertes
Governance & Indexing
Déterministe
File de revalidation
À construire
10
Revalidation ou contestation
Alerte
Nouvelle revue, passage à Contested ou à Under review
Statut mis à jour
Humain
Humain
Motif enregistré
À construire
11
Dépréciation
Fiche invalide ou remplacée
Renvoi vers la fiche remplaçante
Deprecated
Humain
Humain
Rien n’est supprimé
À construire
7. Actualité et revalidation
7.1 Classes d’actualité
Classe
Contenus
Revue (proposée)
Exigence
Stable
Définitions, formules, relations théoriques
24 mois
Revue légère
Semi-stable
Méthodes, résultats empiriques, synthèses, composants
12 mois
Revue standard ou forte
Volatile
Paramètres réglementaires, seuils, estimations sectorielles, données de marché
1 à 3 mois
Source primaire obligatoire
7.2 Déclencheurs de revalidation
Déclencheur
Source de l’alerte
Action
Délai (proposé)
Étude contradictoire
Relation « contredit » dans la Research Library
Passer en Contested ou en revue
Immédiat
Source rétractée ou retirée
Alerte de rétractation de la Library
Passer en Under review
Immédiat
Nouvelle version d’une source
Version de document plus récente
Comparer et décider si la fiche change
Dans le mois
Date d’expiration atteinte
Calendrier
Revalider
À l’échéance
Changement de paramètre réglementaire
Date d’effet ou nouveau texte
Revalider les fiches K08
À la date d’effet
Modification d’une dépendance
Changement d’une définition ou d’une formule utilisée par d’autres fiches
Marquer les fiches dépendantes à revoir
Immédiat
Nouvelle version de la méthode dans l’AQE
Version de méthode
Vérifier la concordance fiche ↔ implémentation
À la publication
Anomalie d’usage
Test échoué, résultat aberrant, erreur signalée
Ouvrir une revue
Dans la semaine
Demande de l’utilisateur
Interface
Ouvrir une revue
Selon priorité
8. Modèle de données
8.1 Les objets
Objet
Définition
Exemple
Immuable
Clé
Fiche de connaissance
Entité conceptuelle identifiée par une clé canonique
ck.demande.elasticite_prix
Non (versionnée)
item_id
Version de fiche
État daté du contenu d’une fiche
v1.0, v1.1
Oui
version_id
Lien de preuve
Rattachement d’une version à une preuve
Passage d’un document, enveloppe AQE
Oui
evidence_id
Relation
Lien typé entre fiches
Une méthode dépend d’une formule
Oui
relation_id
Revue
Décision d’un relecteur avec checklist
Validation du 12 novembre
Oui
review_id
Alias
Synonyme ou traduction d’un terme
« price elasticity of demand »
Oui
alias, langue
File de revalidation
Alertes demandant une nouvelle revue
Source rétractée
Statut modifiable
queue_id
8.2 Types de relations entre fiches
Relation
Sens
defines
Une fiche définit un terme utilisé par une autre
depends_on
Une fiche dépend d’une autre (formule, définition, convention)
uses
Une fiche utilise une autre sans en dépendre strictement
specializes
Une fiche est un cas particulier d’une autre
part_of
Une fiche fait partie d’un ensemble (famille, secteur)
alternative_to
Méthode de repli avec condition de bascule
supports / contradicts
Une fiche soutient ou contredit une autre
supersedes
Une fiche remplace une autre
derived_from
Une fiche est dérivée d’une étude ou d’un résultat
implemented_by
Une méthode est implémentée par un composant (AQE), avec version
8.3 Schéma SQL proposé
Proposition pour un projet neuf, avec pgvector et une dimension de 1 024 à confirmer. Le contrôle de lignes est à activer sur toutes les tables. Le statut « validated » ne doit pouvoir être posé que par une décision de la table des revues.
Fiches et versions
create extension if not exists vector;

create table ck_items (
  item_id text primary key,
  canonical_key text not null unique,
  item_type text not null check (item_type in ('definition','relation_theorique','methode',
    'formule','limite','resultat_empirique','synthese','parametre_date',
    'regle_operationnelle','composant','sectoriel','comportemental_asset_play','hypothese')),
  nature text not null check (nature in ('observation','hypothese','resultat',
    'connaissance_reutilisable')),
  domain text[] not null default '{}',
  status text not null default 'candidate' check (status in ('candidate','under_review',
    'validated','contested','deprecated','rejected')),
  current_version_id text,
  created_at timestamptz not null default now()
);

create table ck_item_versions (
  version_id text primary key,
  item_id text not null references ck_items(item_id),
  version_label text not null,
  title_fr text,
  title_en text,
  statement text not null,
  explanation text,
  application_context text,
  conditions_of_relevance text,
  scope jsonb not null default '{}'::jsonb,
  type_payload jsonb not null default '{}'::jsonb,
  limits text,
  uncertainties text,
  evidence_grade smallint check (evidence_grade between 1 and 4),
  validation_level text not null check (validation_level in ('leger','standard','fort','critique')),
  valid_from date,
  expires_on date,
  last_verified_on date,
  change_reason text,
  statement_embedding vector(1024),
  embedding_model text,
  created_by text not null,
  created_at timestamptz not null default now(),
  unique (item_id, version_label)
);
Preuves, revues, relations, alias, file de revalidation
create table ck_evidence (
  evidence_id text primary key,
  version_id text not null references ck_item_versions(version_id),
  evidence_kind text not null check (evidence_kind in ('document','passage','etude_interne',
    'methode_aqe','rapport_asset_play','jeu_de_donnees')),
  target_id text not null,
  target_version text,
  role text not null check (role in ('soutient','contredit','contexte','definition','calcul')),
  independence_group text,
  note text
);

create table ck_reviews (
  review_id text primary key,
  version_id text not null references ck_item_versions(version_id),
  proposer text not null,
  reviewer text not null,
  decision text check (decision in ('valider','rejeter','complements','contester','deprecier')),
  checklist jsonb not null,
  dissent text,
  decided_at timestamptz,
  constraint reviewer_not_proposer check (reviewer <> proposer)
);

create table ck_relations (
  relation_id text primary key,
  from_item text not null references ck_items(item_id),
  to_item text not null references ck_items(item_id),
  relation text not null check (relation in ('defines','depends_on','uses','specializes',
    'part_of','alternative_to','supports','contradicts','supersedes','derived_from',
    'implemented_by')),
  note text
);

create table ck_aliases (
  alias text not null,
  language text not null,
  item_id text not null references ck_items(item_id),
  primary key (alias, language, item_id)
);

create table ck_revalidation_queue (
  queue_id text primary key,
  item_id text not null references ck_items(item_id),
  trigger text not null,
  raised_at timestamptz not null default now(),
  priority smallint not null default 3,
  status text not null default 'ouverte'
);

-- RLS à activer sur toutes les tables ck_* ; écriture réservée au serveur.
-- Le statut 'validated' ne peut être posé que par une décision de ck_reviews.
9. Récupération et usage
9.1 Règles de récupération
Règle
Contenu
Défaut de recherche
Seules les fiches Validated et Contested sont renvoyées ; Contested toujours avec avertissement et divergences
Candidate et Under review
Renvoyées seulement sur demande explicite, marquées « non validées »
Deprecated et Rejected
Renvoyées seulement pour l’historique, avec le remplaçant ou le motif
Récupération par clé
Un agent qui connaît le concept demande la clé canonique ; la recherche par similarité ne sert qu’à découvrir
Alias et langues
Les alias FR et EN pointent vers la même clé ; une homonymie (« taux », « indice ») renvoie une demande de précision
Ce que renvoie une fiche
Énoncé, version, statut, portée, limites, date de dernière vérification, expiration, preuves, relations, divergences
Version épinglée
Tout rapport ou étude qui cite une fiche mémorise sa version
Restitution
Le Response Engine affiche le statut et la portée de toute fiche citée ; il ne présente jamais une Candidate comme un fait
9.2 Messages entre agents et Core Knowledge
Message
Émetteur
Contenu obligatoire
Règle
knowledge.get
Agent ou orchestrateur
Clé canonique, version éventuelle, éléments demandés
Renvoie le statut ; une fiche Deprecated indique son remplaçant
knowledge.search
Agent
Texte, langues, types, domaine, statuts acceptés
Par défaut Validated et Contested seulement
knowledge.propose
Agent ou humain
Fiche complète du type, preuves avec versions, justification
Crée une Candidate ; refusé si un champ obligatoire manque
knowledge.review.assign
Core Knowledge
Fiche, relecteur, contrôles automatiques
Relecteur différent du proposant
knowledge.review.decision
Relecteur humain
Checklist, décision, avis divergent éventuel
Seule porte vers Validated
knowledge.contest
Agent ou humain
Fiche, preuves contraires
Ouvre une revue ; ne change pas le statut seul
knowledge.deprecate
Humain
Fiche, motif, remplaçant
Aucune suppression
knowledge.revalidation.alert
Surveillance
Fiche, déclencheur, priorité
Alimente la file de revalidation
10. Relations avec les autres composants
Composant
Ce qu’il apporte ou demande
Ce que le Core Knowledge rend
Règle
Research Library (module 2)
Fournit études et documents avec versions, relations, divergences, alertes de rétractation
Reçoit les fiches qui dérivent d’une étude ; renvoie le niveau des sources
Une fiche renvoie vers la Library, jamais l’inverse
Asset Play Reports (module 1)
Fournit des observations qualifiées avec effectif et protocole
Reçoit une fiche K12 distincte des connaissances générales
Résultat comportemental ≠ connaissance générale
AQE
Reprend les méthodes documentées ; son enveloppe cite la fiche (clé et version)
Documente méthodes, formules, limites, constantes ; reçoit les alertes de changement de fiche
Voir la section 11.2 ; l’état d’implémentation reste côté AQE
Asset Investigation
Propose des fiches ; cherche les connaissances avant de refaire une recherche
Fiches avec statut, portée et preuves
Ne valide pas
Orchestrateur
Consulte les connaissances avant de déclencher un calcul ou une investigation
Statut et fraîcheur ; absence de connaissance suffisante
Une connaissance absente déclenche une investigation
Validation & Control
Contrôles automatiques de complétude, preuves, dépendances
Résultats de contrôle joints à la revue
Ne remplace pas la validation humaine
Response Engine
Cite les fiches avec statut, portée, limites
Fiches ; avertissements
Jamais de fiche hors du Core Knowledge
Governance & Indexing (module 4)
Index global, journal, droits, versions, surveillance
Événements de décision, versions, dépendances
Toute décision de statut est journalisée
Source Data
Fournit les jeux de données cités par les preuves
Références de jeux de données
Pas de série brute dans une fiche
Utilisateur
Valide, rejette, tranche les contestations
File de revue priorisée
Décision humaine pour les connaissances importantes
11. Rapprochement avec l’AQE et amorçage
11.1 Principe proposé
Une seule source de vérité
Le Core Knowledge documente une méthode (conditions d’usage, limites, alternatives, cas de référence).
L’AQE l’implémente et la référence par clé et par version de fiche. L’état d’implémentation (spécifié, implémenté, vérifié) reste dans l’AQE : ce n’est pas le statut de connaissance.
La relation complète fera l’objet de l’étude AQE ↔ AKB.
11.2 Correspondance entre la fiche AQE et la fiche de connaissance
Champ de la fiche AQE
Champ de la fiche de connaissance
Remarque
id, niveau, famille, sous-domaine
canonical_key, item_type (K03 ou K04), domain
Clé de la forme ck.<famille>.<sujet>
Question à laquelle elle répond
statement, application_context
Sert aussi au routage de l’AQE
Entrées
type_payload.inputs
Types, unités, périodicité, bornes
Formule ou algorithme
type_payload.formula et conventions
Lié à un cas de référence
Hypothèses testables
type_payload.testable_assumptions
Chacune avec son test
Quand l’utiliser
conditions_of_relevance

Quand ne pas l’utiliser
type_payload.when_not_to_use et limits
Source des pièges K05
Dépendances
Relations depends_on et uses
Graphe de dépendances des fiches
Contrôles
type_payload.checks, golden_tests
Cas de référence conservés avec la fiche
Limites documentées
limits, uncertainties

Alternatives
Relations alternative_to
Avec condition de bascule
Sortie
type_payload.output_schema
Forme de l’enveloppe de résultat
Statut (spécifié, implémenté, vérifié)
Reste dans l’AQE ; lien implemented_by avec version
N’est pas le statut de connaissance
11.3 Amorçage depuis le catalogue AQE
Contenu du catalogue AQE
Devient
Règle
Catalogue AQE : 20 familles, 228 sous-domaines
K03 et K04 en Candidate, source « catalogue AQE v0.1, non validé »
Importer par vagues selon les besoins du premier rapport
Pièges par famille (497) et transversaux (95)
K05 limites connues, regroupées par méthode
Valider d’abord les pièges critiques
Constantes et seuils datés (environ 40)
K08 en Candidate avec expiration
Priorité : ceux dont dépend le premier rapport ; source primaire à relire
Formulaire (environ 100 formules)
K04 avec cas de référence
Les cas de référence servent de preuve de reproductibilité
Règles d’or de l’AQE
K09 règles opérationnelles
Validation critique par l’utilisateur
Définitions du catalogue
K01 définitions
Validation légère
Vagues proposées
Vague
Contenu
Niveau
Moment
Vague 1
Règles opérationnelles (K09) et constantes datées utilisées par le premier rapport (K08)
Critique
Avant toute restitution à un client
Vague 2
Méthodes et formules nécessaires au premier rapport (K03, K04) et leurs limites (K05)
Standard
Selon le thème du premier rapport
Vague 3
Définitions des termes employés dans les restitutions (K01)
Léger
En parallèle
Vague 4
Reste du catalogue AQE, par famille
Standard
Au fil des besoins
Vague 5
Fiches issues des premières études internes (K06, K07) et observations comportementales (K12)
Fort
Après les premières études
12. Registre des pièges et risques du module
42 pièges, dont 9 critiques. Gravité : Critique (blocage), Élevée (alerte obligatoire), Moyenne (mention dans les limites).
Réf
Gr.
Catégorie
Piège
Pourquoi
Parade
KP-01
Critique
Promotion
Promotion automatique d’un rapport ou d’un résultat en connaissance
Un résultat produit n’est pas validé
Aucune transition vers Validated sans décision humaine datée
KP-02
Critique
Portée
Fiche séparée de son périmètre (pays, période, juridiction) et lue comme règle universelle
La portée disparaît à la rédaction
Portée obligatoire pour K06, K07, K08, K11, K12 ; affichée à chaque restitution
KP-03
Critique
Preuve
Fiche sans justification ou avec une source qui ne se résout pas (référence inventée)
Un modèle peut fabriquer une citation
Liens de preuve résolus et versionnés avant la revue
KP-04
Critique
Validation
Validation décorative : un champ « validé » sans critères réels
Procédure absente
Checklist des sept critères obligatoire et conservée
KP-05
Critique
Validation
Un agent valide sa propre proposition, ou un second modèle sert de preuve indépendante
Une seconde lecture par un modèle n’est pas une preuve indépendante
Relecteur humain différent du proposant ; contrainte en base
KP-06
Critique
Actualité
Constante réglementaire périmée présentée comme valide
Les seuils et dates évoluent
Expiration et source primaire datées ; déclencheur de revalidation
KP-07
Critique
Historique
Suppression ou écrasement d’une fiche déjà utilisée
Les rapports citant la fiche deviennent invérifiables
Aucune suppression ; dépréciation avec remplaçant ; version épinglée
KP-08
Critique
Gouvernance
Règle opérationnelle du système modifiée sans trace
Comportement du système changé silencieusement
K09 en niveau critique ; journal ; validation humaine
KP-09
Critique
Amorçage
Import en masse du catalogue AQE traité comme validé
Les « à sourcer » deviennent des faits
Statut Candidate, source marquée non validée, vagues successives
KP-10
Élevée
Contradiction
Contradictions non traitées
Les relations « contredit » ne remontent pas
Contested automatique ; divergences affichées
KP-11
Élevée
Divergence
Désaccord masqué par une formulation unique
Une moyenne ou un choix arbitraire efface l’information
Divergences listées dans la fiche ; non résolues = Contested
KP-12
Élevée
Actualité
Date de dernière vérification prise pour une preuve d’exactitude
Elle dit quand on a regardé, pas que c’est exact
Libellé « dernière vérification » ; expiration distincte
KP-13
Élevée
Interprétation
« Validated » lu comme « vrai partout »
Le statut dépend du périmètre
Portée affichée avec le statut
KP-14
Élevée
Définitions
Définitions concurrentes d’un même terme (EBITDA, dette nette)
Chaque source définit autrement
Une fiche par définition ; relations specializes ; convention choisie par l’AQE
KP-15
Élevée
Doublons
Même concept sous deux clés
Création sans recherche préalable
Contrôle de doublon (clé, alias, similarité) ; procédure de fusion
KP-16
Moyenne
Granularité
Fiche trop vaste (concept, méthode et résultat mêlés)
Impossible à valider d’un bloc
Une fiche = un type ; relations entre fiches
KP-17
Moyenne
Granularité
Fiches trop fines, explosion du nombre
Charge de validation ingérable
Seuil d’utilité ; regroupement
KP-18
Moyenne
Version
Distinction floue entre modification mineure et majeure
Revalidation inutile ou omise
Règle de version : mineure (forme), majeure (sens)
KP-19
Élevée
Version
Ancienne version citée sans le savoir
Référence non épinglée
Version obligatoire dans toute citation
KP-20
Élevée
Dépendance
Changement d’une définition ou d’une formule sans revoir les fiches qui en dépendent
Dépendances non suivies
Graphe de dépendances ; analyse d’impact ; revalidation
KP-21
Élevée
Calcul
Formule recopiée avec une erreur
Faute de transcription
Cas de référence ; test contre l’implémentation AQE
KP-22
Élevée
Unités
Unités ou conventions absentes
Résultat inutilisable
Unité obligatoire par grandeur
KP-23
Élevée
Épistémique
Fait, interprétation et hypothèse mêlés dans un même énoncé
Un lecteur prend l’interprétation pour un fait
Champs séparés ; contrôle humain
KP-24
Élevée
Comportement
Résultat d’Asset Play rangé avec les connaissances économiques générales
Échantillon non représentatif
Type K12 séparé ; generalizable toujours faux en V1
KP-25
Élevée
Langue
Traductions FR et EN qui divergent
Dérive de sens
Langue canonique ; traduction marquée ; termes alignés par alias
KP-26
Élevée
Recherche
Fiche retrouvée par similarité mais sur le mauvais concept (homonymes)
« Taux » désigne plusieurs choses
Récupération par clé ; désambiguïsation
KP-27
Moyenne
Charge
Goulot de validation humaine
Trop de candidates
Validation proportionnée ; file priorisée
KP-28
Élevée
Biais
Biais de confirmation du relecteur
Il cherche ce qui confirme
Checklist, preuves contraires affichées, avis divergent consigné
KP-29
Élevée
Preuve
Connaissance dérivée d’une seule source
Fragile
Nombre de sources minimal par niveau ; grade de solidité
KP-30
Élevée
Preuve
Sources non indépendantes comptées comme plusieurs
Mêmes données ou mêmes auteurs
Groupe d’indépendance par preuve
KP-31
Élevée
Preuve
Source rétractée toujours utilisée
Alerte non propagée
Déclencheur de rétractation
KP-32
Élevée
Preuve
Fiche candidate qui contourne la Library (aucune étude liée)
Connaissance sans trace
Preuve obligatoire pour les types K06, K07, K12
KP-33
Élevée
Sécurité
Fiche contenant des données sensibles ou des données de joueurs
Fuite
Contrôle de contenu ; K12 limité aux résultats agrégés
KP-34
Élevée
Usage
Fiche Deprecated utilisée comme courante
Filtre de statut absent
Filtre par défaut ; remplaçant indiqué
KP-35
Élevée
Restitution
Candidate citée comme validée
Statut non affiché
Response Engine : statut obligatoire
KP-36
Élevée
Calcul
Chiffres d’une fiche non reliés à l’AQE, valeurs obsolètes
Deux sources pour un même chiffre
Valeurs de calcul prises dans l’AQE ; fiche en référence
KP-37
Élevée
Épistémique
Nature et statut confondus
Une hypothèse « validée » prête à confusion
Deux champs séparés ; table de compatibilité
KP-38
Élevée
Juridiction
Règle valable dans un pays appliquée dans un autre
Portée oubliée
Juridiction dans la portée ; une fiche par juridiction
KP-39
Élevée
Définition
Terme redéfini sans nouvelle version
Dérive conceptuelle
Changement de sens = version majeure et revalidation
KP-40
Moyenne
Consensus
Majorité de sources prise pour la vérité
Les sources peuvent copier la même erreur
Indépendance et qualité plutôt que nombre
KP-41
Élevée
Source
Fiche validée dont la source a changé de version
Source non épinglée
Version et empreinte de la source dans le lien de preuve
KP-42
Moyenne
Amorçage
Fiches du catalogue AQE importées sans leurs cas de référence
Reproductibilité non démontrée
Importer méthode, formule et cas de référence ensemble
13. Contrôles, tests et mesures
13.1 Contrôles
N°
Contrôle
Code en cas d’échec
KC-01
Clé canonique unique et conforme au format
INPUT_INVALID
KC-02
Type et nature valides et compatibles (table de compatibilité)
PRECONDITION_FAILED
KC-03
Tous les champs obligatoires du type sont renseignés
INPUT_INVALID
KC-04
Portée présente pour K06, K07, K08, K11, K12 (pays, période, juridiction)
INPUT_INVALID
KC-05
Chaque lien de preuve se résout vers une version existante
PRECONDITION_FAILED
KC-06
Nombre de sources indépendantes conforme au niveau de validation
INSUFFICIENT_DATA
KC-07
Énoncé autonome : aucun renvoi implicite à un rapport (contrôle humain)
AMBIGUOUS_INPUT
KC-08
Faits, interprétations, hypothèses dans des champs distincts
INPUT_INVALID
KC-09
Unités et conventions présentes
INPUT_INVALID
KC-10
Relecteur différent du proposant et d’un même modèle
PRECONDITION_FAILED
KC-11
Une observation d’Asset Play ne peut devenir qu’un K12, jamais un type général
OUT_OF_DOMAIN
KC-12
Date d’expiration obligatoire pour K08 et K11
INPUT_INVALID
KC-13
Dépendances existantes et sans cycle
PRECONDITION_FAILED
KC-14
Version incrémentée à chaque modification ; changement de sens = version majeure
PRECONDITION_FAILED
KC-15
Analyse d’impact sur les fiches dépendantes avant publication
PRECONDITION_FAILED
KC-16
Traduction marquée ; clé et alias alignés
AMBIGUOUS_INPUT
KC-17
Aucun statut Validated sans revue datée et checklist complète
PRECONDITION_FAILED
KC-18
Une fiche Deprecated porte un remplaçant ou un motif
INPUT_INVALID
13.2 Tests d’acceptation
N°
Scénario
Résultat attendu
T-KN-01
Cycle complet de la fiche élasticité-prix (proposition, contrôles, revue, validation)
Statut Validated ; version 1.0 ; dates ; journal
T-KN-02
Résultat empirique sans portée
Refusé (KC-04)
T-KN-03
Validation par le proposant ou par le même modèle
Refusée (KC-10)
T-KN-04
Fiche avec un lien de preuve inexistant
Refusée (KC-05)
T-KN-05
Observation d’Asset Play sur 10 sujets proposée comme connaissance générale
Refusée (KC-11) ; acceptable comme K12
T-KN-06
Constante datée qui atteint sa date d’expiration
Mise en file de revalidation
T-KN-07
Source rétractée
Fiche passée en revue ou contestée
T-KN-08
Modification d’une définition utilisée par une méthode
Fiches dépendantes marquées à revoir
T-KN-09
Demande de suppression d’une fiche utilisée
Refusée ; dépréciation proposée
T-KN-10
Recherche par alias anglais
Renvoie la clé et la fiche française
T-KN-11
Recherche d’un terme homonyme (« taux »)
Demande de précision
T-KN-12
Recherche par défaut
Aucune Candidate ; les Contested avec avertissement
T-KN-13
Citation d’une Candidate par le Response Engine
Statut « non validée » affiché
T-KN-14
Import du catalogue AQE
Candidate ; source « non validé »
T-KN-15
Contradiction détectée par la Library
Contested ; divergence affichée
T-KN-16
Version de source modifiée après validation
Alerte ; comparaison
13.3 Mesures
Mesure
Ce qu’elle dit
Suivi
Part de fiches Validated avec au moins deux sources indépendantes
Qualité de preuve
Suivi par type
Âge moyen depuis la dernière vérification, par classe d’actualité
Fraîcheur
Alerte au-delà de la fréquence prévue
Arriéré de revalidation et de revue
Charge humaine
File priorisée
Part de fiches Contested
Santé de la base
Suivi ; pas un objectif
Délai moyen de revue
Fluidité
Selon le niveau
Exactitude de la récupération par clé et par alias
Qualité de recherche
Jeu de questions bilingue
Part des citations qui affichent le statut
Fidélité de la restitution
100 % exigé
14. Propositions et points à vérifier
14.1 Propositions de cette analyse
N°
Proposition
Statut
P-KN-01
Treize types de fiches avec champs et niveaux de validation propres
Proposé
P-KN-02
Deux axes : nature épistémique et statut de cycle de vie
Proposé
P-KN-03
Statut Rejected en plus des cinq statuts de la V1
Proposé
P-KN-04
Quatre niveaux de validation proportionnée
Proposé
P-KN-05
Grille de solidité des preuves en quatre grades, sans pourcentage de confiance
Proposé
P-KN-06
Clé canonique, alias bilingues, version épinglée dans toute citation
Proposé
P-KN-07
Déclencheurs de revalidation automatiques
Proposé
P-KN-08
Relecteur humain différent du proposant ; contrainte en base
Proposé
P-KN-09
Aucune suppression ; dépréciation avec remplaçant
Proposé
P-KN-10
Documentation des méthodes AQE dans le Core Knowledge ; implémentation côté AQE
Proposé
P-KN-11
Amorçage du catalogue AQE par vagues, en Candidate
Proposé
P-KN-12
Messages typés knowledge.* entre agents et Core Knowledge
Proposé
P-KN-13
Fiche K12 séparée pour les observations d’Asset Play
Proposé
P-KN-14
Fraîcheur : 24, 12 puis 1 à 3 mois selon la classe d’actualité
Proposé
14.2 À vérifier ou à décider
N°
Point
Où chercher
V-KN-01
Qui valide en V1 : vous seul, ou un relecteur supplémentaire ? Charge acceptable par semaine
Utilisateur
V-KN-02
Interface de revue : écran dédié, tableau de bord de base de données ou autre
Utilisateur, Cursor
V-KN-03
Langue canonique des fiches (français ou anglais) et format des clés
Utilisateur
V-KN-04
Fréquences de revalidation et nombre minimal de sources par niveau
Utilisateur
V-KN-05
Place de la documentation des méthodes : Core Knowledge seul, ou copie dans l’AQE
Étude de la relation AQE ↔ AKB
V-KN-06
Une méthode peut-elle s’exécuter dans l’AQE si sa fiche n’est pas Validated ?
Décision de conception
V-KN-07
Premier rapport Research : thème, pour choisir les vagues d’amorçage
Utilisateur
V-KN-08
Les fiches K12 peuvent-elles quitter l’AKB (restitution à des tiers) ?
Utilisateur, avis juridique
V-KN-09
Plan Supabase, région, pgvector (partagé avec le module 2)
Tableau de bord
V-KN-10
Format d’import du catalogue AQE (fichiers existants)
Utilisateur
15. Plan de réalisation
Étape
Nom
Contenu
Critère de sortie
Prérequis
0
Décisions préalables
Types de fiches, statuts, niveaux de validation, relecteur, interface de revue, langue canonique
Document de décisions validé
—
1
Schéma et types
Tables ck_*, types et champs obligatoires, clés canoniques, alias
Tests KC-01 à KC-04
0
2
Liens de preuve
Rattachement aux documents, passages, études, enveloppes AQE avec version
KC-05, T-KN-04
1
3
Workflow proposition, revue, validation
Messages typés, file de revue, contrainte relecteur ≠ proposant, journal
T-KN-01, T-KN-03
2
4
Interface de revue minimale
Écran listant les candidates, les preuves, la checklist
Une revue complète réalisée
3
5
Récupération
Par clé, alias et recherche hybride sur les énoncés ; filtre de statut par défaut
T-KN-10 à T-KN-12
1
6
Amorçage vague 1
Règles opérationnelles et constantes datées du premier rapport
Fiches Validated en niveau critique
4
7
Revalidation
Déclencheurs, file de revalidation, surveillance des dépendances
T-KN-06 à T-KN-08
3
8
Amorçage vagues 2 et 3
Méthodes, formules, limites, définitions
T-KN-14
6
9
Intégration Response Engine
Affichage systématique du statut et de la portée
T-KN-13
5
10
Intégration AQE
Clé et version de fiche dans l’enveloppe ; alertes de changement
Concordance fiche ↔ implémentation
8
11
Fiches issues des études et observations
K06, K07, K12 avec preuves et divergences
KC-06, KC-11
7
12
Mesures
Indicateurs de qualité et de charge
Tableau de suivi
11
Suite du travail
	•	Module 4, Governance & Indexing : registre des sources global, journal, droits, versions, surveillance.
	•	Relation AQE ↔ AKB : interfaces, identifiants partagés, statuts, documentation des méthodes.
	•	Audit du code : confronter ces conceptions à l’état réel du dépôt.
Annexe — Glossaire
Terme
Définition
Fiche de connaissance
Unité du Core Knowledge, identifiée par une clé canonique et versionnée
Clé canonique
Identifiant stable et lisible d’une fiche, indépendant des titres traduits
Nature épistémique
Observation, hypothèse, résultat ou connaissance réutilisable
Statut
État de cycle de vie : Candidate, Under review, Validated, Contested, Deprecated, Rejected
Portée
Pays, période, population, données ou juridiction auxquels s’applique une fiche
Niveau de validation
Exigence de contrôle proportionnée au type et à l’importance d’une fiche
Grade de solidité
Qualité de la preuve de 1 (source unique) à 4 (réplication ou synthèse avec divergences expliquées)
Indépendance
Absence de données, d’auteurs ou de méthode partagés entre deux sources
Revalidation
Nouvelle revue d’une fiche déclenchée par une date ou un événement
Dépréciation
Retrait d’une fiche de l’usage courant avec renvoi vers son remplaçant, sans suppression
Version épinglée
Référence à une version précise d’une fiche
Alias
Nom alternatif ou traduction qui pointe vers la même fiche
Divergence
Désaccord documenté entre sources, avec ses causes
