# AKB Module 2 — Research Library

Extrait texte du document Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`.

ASSET IA · AKB
Module 2 : Research Library
Analyse de réalisation : où chercher, comment stocker, comment retrouver
Rubrique
Détail
Statut
Analyse de conception v0.1, avant implémentation
Date
30 octobre 2026
Contenu
21 sources cataloguées avec leur mode d’accès, 10 objets de données, schéma SQL proposé, 40 pièges (dont 4 critiques), 13 contrôles, 16 tests, 14 étapes de réalisation
Vérifications en ligne
OpenAlex, Crossref, arXiv, IMF, Supabase, conditions de SSRN et du NBER, le 30 octobre 2026. Chaque source du catalogue indique son niveau de vérification.
Convention des statuts
Décidé, Existant, Proposé, À vérifier (section 1.1)
Avertissement
Ce document décrit une conception. Les conditions et limites d’API changent : le niveau de vérification de chaque source (Officielle, Secondaire, Non contrôlée) doit être lu avant de coder. Les points juridiques sont à valider par un juriste.
Table des matières
Word propose de mettre à jour les champs à l’ouverture : répondre « Oui » pour recalculer les numéros de page.

1. Synthèse	4
1.1 Objet du module et conventions	4
1.2 Décisions de conception	4
1.3 Ce que fixent vos réponses de cadrage	5
1.4 Sources de cette analyse	5
2. Contexte et périmètre	6
2.1 Les deux ensembles	6
2.2 Ce que la Library ne fait pas	6
2.3 Frontière avec Source Data et les autres modules	6
3. Où chercher les études	7
3.1 Hiérarchie de fiabilité des sources	7
3.2 Catalogue des sources et modes d’accès	7
3.3 Comment les documents arrivent dans la bibliothèque	9
3.4 Corpus de départ	9
4. Chaîne d’ingestion de bout en bout	10
4.1 Les étapes	10
4.2 Qui fait quoi	10
5. Modèle de données	12
5.1 Les objets	12
5.2 Les champs de chaque objet	12
5.3 Relations entre objets	14
5.4 Identifiants	14
5.5 Schéma SQL proposé	15
5.6 Capacité du plan gratuit de Supabase	18
6. Statuts et qualification	19
6.1 Six axes à ne pas confondre	19
6.2 Cycle de vie d’une étude interne	19
7. Licences, droits et stockage	20
7.1 Quatre classes de droits	20
7.2 Classement provisoire des sources	20
7.3 Points juridiques	20
8. Indexation et recherche	21
8.1 Niveaux d’indexation	21
8.2 Pipeline de recherche	21
8.3 Découpage et indexation	21
8.4 Questions que la bibliothèque doit savoir traiter	22
8.5 Messages entre agents et bibliothèque	22
9. Relations et divergences	24
9.1 Types de relations	24
9.2 Causes d’une divergence	24
9.3 Règles	24
10. Études internes (Internal Research)	25
10.1 Cycle de production d’une étude	25
10.2 Dossier de preuves	25
11. Relations avec les autres composants	26
12. Registre des pièges et risques du module	27
13. Contrôles, tests et mesures	29
13.1 Contrôles d’entrée	29
13.2 Tests d’acceptation	29
13.3 Mesures de qualité de la recherche	30
14. Propositions et points à vérifier	31
14.1 Propositions de cette analyse	31
14.2 À vérifier	31
15. Plan de réalisation	33
Suite du travail	33
Annexe — Glossaire	34

1. Synthèse
1.1 Objet du module et conventions
	•	La Research Library conserve les études complètes, internes et externes, avec leur contexte, leur provenance et leur statut.
	•	Elle permet de retrouver un document original, de comprendre ses conditions de production, d’examiner ses conclusions et de relier les recherches entre elles.
	•	Elle conserve les divergences entre études au lieu de les effacer.
	•	Elle n’est pas le répertoire des conclusions finales : les conclusions réutilisables vont au Core Knowledge, avec un lien vers l’étude.
	•	Elle ne contient pas les séries de données brutes (Source Data) ni les rapports d’Asset Play (module 1).

Statut
Signification
Décidé
Exprimé par le porteur du projet dans ses réponses.
Existant
Constaté dans un document fourni ou confirmé comme déjà en place.
Proposé
Proposition de conception de cette analyse, à valider.
À vérifier
Fait inconnu ou non confirmé : à contrôler à la source, dans le code ou dans les conditions applicables.

Vérification d’une source
Signification
Officielle
Lu sur la page ou la documentation officielle de la source, le 30 octobre 2026
Secondaire
Rapporté par un tiers (article, paquet logiciel) : à confirmer sur la source officielle avant de coder
Non contrôlée
Connaissance générale non vérifiée en ligne pour ce document : à vérifier avant de coder
1.2 Décisions de conception
N°
Décision
Statut
Origine
D1
Deux ensembles distincts : Internal Research (travaux produits en interne) et External Research (publications externes)
Décidé
Rapport AKB V1, section 6.1
D2
Priorité aux sources primaires, institutionnelles et scientifiques ; la presse sert de contexte, pas de preuve
Décidé
Réponse 16
D3
Démarrer avec des sources gratuites et des API déjà disponibles ; abonnements payants seulement si valeur mesurable
Décidé
Réponse 17
D4
La politique de stockage dépend des droits de chaque source : l’AKB doit fonctionner même sans le texte intégral
Décidé
Réponse 18
D5
Français et anglais en priorité ; langue d’origine toujours conservée ; une traduction n’écrase jamais le texte source
Décidé
Réponse 19
D6
Corpus de départ limité, pertinent et bien documenté ; pas des milliers de documents peu qualifiés
Décidé
Réponse 20
D7
Indexation à plusieurs niveaux : document, section, passage, tableau et série chiffrée, relations
Décidé
Réponse 24
D8
Validation humaine des connaissances importantes en V1 ; un agent propose mais ne valide pas
Décidé
Réponse 22
D9
Les agents échangent des messages structurés, validés par un schéma, lisibles par un humain
Décidé
Réponse 25
D10
Les documents publics peuvent passer par Mistral (Embed, OCR, extraction) sous réserve des licences ; minimisation pour le reste
Décidé
Réponse 23
D11
Supabase est l’option d’infrastructure ; le plan reste gratuit pour construire l’architecture
Décidé
Réponses 10 et 21
D12
Registre des sources avec date de vérification des conditions : aucune limite d’API codée en dur
Proposé
Les conditions de plusieurs API ont changé en 2026
D13
Hiérarchie de fiabilité des sources en cinq niveaux (T1 à T5), distincte de la vérité d’un contenu
Proposé
Réponse 16 : les sources n’ont pas la même fiabilité
D14
Un document a trois dates (publication, version, collecte) et un identifiant canonique avec identifiants alternatifs
Proposé
Éviter les doublons arXiv, NBER, SSRN, revue
D15
Recherche hybride (texte, vecteur, filtres) ; les chiffres et identifiants se retrouvent par filtre, pas par vecteur
Proposé
Un vecteur ne retrouve pas un chiffre exact
D16
Chaque réponse de recherche indique le périmètre couvert (sources interrogées, date du dernier moissonnage)
Proposé
Éviter de conclure sur une absence
D17
Les métadonnées viennent d’abord des API de référence (Crossref, OpenAlex, source) ; le modèle de langage n’extrait que ce qui manque, avec marquage
Proposé
Un modèle peut se tromper sur auteurs, dates et unités
D18
Les séries de données (FRED, IMF, BCE…) relèvent de Source Data ; la Library garde les documents et des références de jeux de données
Proposé
Frontière à valider
1.3 Ce que fixent vos réponses de cadrage
Question
Réponse retenue
Où chercher ?
Banques centrales (BCE, Fed, BRI), institutions (FMI, OCDE, Banque mondiale), statistiques publiques (INSEE, Eurostat), recherche (NBER, SSRN, arXiv), marchés et entreprises selon droits, presse économique en contexte
Gratuit ou payant ?
Gratuit d’abord ; les abonnements ne viennent que s’ils apportent une valeur mesurable
Copie ou lien ?
Selon les droits : copie si la licence le permet ; sinon métadonnées, lien, extraits permis et résultats d’analyse licites
Langues ?
Français et anglais ; langue d’origine conservée ; traductions identifiées
Volume ?
Non fixé ; corpus limité et qualifié, intégration progressive avec dédoublonnage et contrôle des dates ; inventaire préalable
Infrastructure ?
Supabase envisagé : Postgres (métadonnées, relations), pgvector (embeddings), Storage (fichiers autorisés) ; région et plan à confirmer
Qui valide ?
Humain pour les connaissances importantes ; les agents automatisent les contrôles simples
Fournisseurs de modèles ?
Documents publics : Mistral possible sous licence ; données de joueurs : jamais par défaut
Indexation ?
Document, sections, passages, tableaux et séries chiffrées, relations ; passages liés à leur emplacement exact
Mode de lancement ?
Progressif : structure de l’AKB, quelques sources fiables, recherche et traçabilité, validation, premier rapport
1.4 Sources de cette analyse
Document
Apport
Rapport de cadrage fonctionnel AKB V1
Définition de la Research Library, de Internal Research et External Research, gestion des divergences
Réponses de cadrage, questions 13 à 40
Sources visées, licences, langues, volume, Supabase, validation, fournisseurs de modèles, indexation, messages entre agents
Rapport de décision — Architecture IA retenue
Mistral Small 4 (classification, extraction), Mistral Embed (recherche sémantique), Mistral OCR 4.1 (scans), règles de qualité
Asset AI — Logique générale de fonctionnement
Rôle de Source Data, Investigations, AKB, AQE, Validation & Control, Response Engine
Analyse du module 1 et catalogue AQE
Statuts, enveloppe de résultat, pièges, familles de calcul
Vérifications en ligne du 30 octobre 2026
OpenAlex, Crossref, arXiv, IMF, Supabase, conditions de SSRN et du NBER (voir section 3)

2. Contexte et périmètre
2.1 Les deux ensembles

Internal Research
External Research
Contenu
Investigations, études quantitatives, scénarios, évaluations de modèles, tests de robustesse, réplications, études comparatives
Publications scientifiques, working papers, rapports de banques centrales et d’institutions, statistiques, rapports financiers, documents officiels, publications méthodologiques
Producteur
Asset Investigation ou un processus interne autorisé
Une source externe identifiée
Question clé
Quelles sont ses sources, ses méthodes, ses limites, son statut ?
Quelle est sa provenance, sa version, ses droits, sa fiabilité ?
Risque principal
Une étude terminée est prise pour une connaissance validée
Une source récupérée est prise pour fiable
Règle
Une étude produite ne se confond jamais avec la publication qu’elle analyse
Une source retrouvée n’est pas automatiquement fiable
2.2 Ce que la Library ne fait pas
Limite
Exemple
Conséquence
Texte intégral non stockable
La plupart des working papers et articles protégés
L’AKB garde métadonnées, lien, extraits permis, et ses propres analyses
Pas de données brutes de séries
FRED, IMF, BCE, Eurostat
La Library garde la référence du jeu de données (identifiant, version, date), pas la série
Pas de calcul
Moyennes, régressions, comparaisons
Ils vont à l’AQE ; l’étude interne stocke le résultat et l’enveloppe
Pas de jugement de vérité
Un document stocké n’est pas vrai
Les statuts de vérification et de connaissance sont séparés
2.3 Frontière avec Source Data et les autres modules
Objet
Où il vit
Ce que la Library en garde
Document (étude, article, rapport)
Research Library
Texte, métadonnées, passages, tableaux extraits
Série de données (PIB, taux, prix)
Source Data
La Library garde la référence : fournisseur, identifiant, version (vintage), date
Tableau d’un document (chiffres publiés dans une étude)
Research Library
Tableau extrait avec unités, page, méthode d’extraction, état de vérification
Résultat calculé par l’AQE sur une série
Étude interne (Library) avec l’enveloppe AQE
Résultat, méthode, entrées, hypothèses, limites
Rapport d’Asset Play
Module 1
Résultats comportementaux ; la Library peut les citer comme source interne
Connaissance réutilisable
Core Knowledge
Fiche structurée avec renvoi vers documents et études
3. Où chercher les études
3.1 Hiérarchie de fiabilité des sources
Cinq niveaux proposés. Un niveau décrit l’origine d’un document, jamais la vérité de son contenu.
Niveau
Type
Exemples
À retenir
Types de document
T1
Primaire institutionnel officiel
BCE, Fed, FMI, BRI, OCDE, Banque mondiale, Eurostat, INSEE, Banque de France
Référence pour les faits statistiques et les décisions de politique ; peut contenir des analyses et des opinions de personnel
Rapports, statistiques, bulletins
T2
Publication académique évaluée par les pairs
Articles de revues (identifiés par DOI)
Évaluation par les pairs ne garantit ni l’exactitude ni la réplication ; vérifier rétractations
Articles
T3
Working paper ou préimpression
arXiv, NBER, SSRN, RePEc, working papers d’institutions
Non évalué ou partiellement ; peut changer de version ; peut être retiré
Working papers
T4
Document d’entreprise ou dépôt réglementaire
Dépôts SEC (EDGAR), rapports annuels
Source primaire pour l’entreprise mais source intéressée
Rapports d’entreprise
T5
Presse et contenu secondaire
Presse économique, actualités (Marketaux), blogs
Contexte et détection d’événements ; corroboration exigée avant tout usage comme preuve
Articles de presse
3.2 Catalogue des sources et modes d’accès
Ce catalogue sert de brief pour les adaptateurs de sources. La dernière colonne indique si les limites et conditions ont été lues sur la source officielle. Les lignes « Non contrôlée » doivent être vérifiées avant d’écrire le code.
Source
Niveau
Contenu utile
Accès
Authentification
Limites
Réutilisation
Vérification
arXiv (q-fin, econ, stat)
T3
Préimpressions de finance quantitative, d’économie et de statistique
API de requête (Atom) ; OAI-PMH sur oaipmh.arxiv.org ; flux RSS ; téléchargement en bloc (S3, Kaggle)
Aucune
1 requête toutes les 3 s, 1 connexion à la fois ; 30 000 résultats au plus par requête ; un billet tiers signale un durcissement au 1er octobre 2026 (à confirmer)
Métadonnées en CC0 ; texte sous la licence propre à chaque article
Officielle
Crossref
T2 (métadonnées)
Métadonnées par DOI : articles, working papers, mises à jour et rétractations, références citées
API REST api.crossref.org ; fichier public annuel pour les gros volumes
Aucune ; paramètre mailto pour le « polite pool »
Depuis le 21 juillet 2026 : un enregistrement 5 req/s (public) et 10 req/s (polite) ; listes 1 req/s (public) et 3 req/s (polite) ; limite par adresse e-mail
Métadonnées ouvertes
Officielle
OpenAlex
T2 (métadonnées)
Catalogue scientifique : œuvres, auteurs, institutions, citations, emplacements en accès libre
API REST api.openalex.org ; instantané complet sur S3
Clé API gratuite obligatoire depuis février 2026
Facturation à l’usage : environ 0,10 $ par jour sans clé, environ 1 $ par jour avec une clé gratuite (tarifs changeants) ; 100 résultats par page ; lots de 100 DOI
Données en CC0
Officielle
NBER
T3
Working papers d’économie
Pages de métadonnées (XML, MARC) ; texte selon les conditions d’accès
À vérifier
Téléchargement en masse et republication non autorisés (conditions abonnés)
Droits d’auteur aux auteurs
Officielle (partielle)
SSRN
T3
Working papers de finance, d’économie, de droit
Aucune API publique connue ; pages de résumé
Compte pour certains accès
Conditions d’utilisation : usage personnel et non commercial ; aucun droit de reproduire tout ou partie significative de la bibliothèque
Droits aux auteurs ; contacter l’auteur
Officielle (partielle)
FRED (Réserve fédérale de Saint-Louis)
T1 (données)
Séries économiques ; relève de Source Data
API REST api.stlouisfed.org
Clé gratuite
120 requêtes par minute (source tierce) ; certaines séries portent le droit d’auteur du fournisseur d’origine
À vérifier série par série
Secondaire
FMI (IMF)
T1
World Economic Outlook, statistiques, publications
API SDMX 3.0 sur data.imf.org ; l’ancien service JSON est en cours de retrait ; IFS retiré et réparti en jeux thématiques sans table de correspondance officielle
Aucune pour le WEO ; clé pour certains jeux
Les codes d’anciennes séries ne se résolvent plus ; vérifier chaque jeu de données
À vérifier
Secondaire
BCE (ECB)
T1
Séries (Data Portal), working papers, bulletins
Data Portal : API SDMX REST sur data-api.ecb.europa.eu ; publications sur le site
Aucune
À vérifier
À vérifier
Non contrôlée
Réserve fédérale (Fed)
T1
Publications (notes, working papers), communiqués
Sites et flux RSS ; séries via FRED
Aucune
À vérifier
À vérifier
Non contrôlée
BRI (BIS)
T1
Statistiques, working papers, rapports
Portail de données avec API SDMX et téléchargements en bloc
Aucune
À vérifier
À vérifier
Non contrôlée
OCDE (OECD)
T1
Statistiques et publications
API SDMX (sdmx.oecd.org)
Aucune
Limites de requêtes à vérifier
À vérifier
Non contrôlée
Banque mondiale
T1
Indicateurs, documents et rapports
API Indicateurs v2 ; API Documents & Reports
Aucune
À vérifier
À vérifier
Non contrôlée
Eurostat
T1
Statistiques européennes
API de diffusion (SDMX, JSON-stat)
Aucune
À vérifier
À vérifier
Non contrôlée
INSEE
T1
Séries et statistiques françaises
Portail d’API de l’INSEE
Inscription et jeton
À vérifier
À vérifier
Non contrôlée
Banque de France
T1
Webstat, publications
Webstat et publications
À vérifier
À vérifier
À vérifier
Non contrôlée
Semantic Scholar
T2 (métadonnées)
Graphe de citations, résumés
API
Clé conseillée
À vérifier
À vérifier
Non contrôlée
Unpaywall
T2 (métadonnées)
Emplacements légaux en accès libre d’un article par DOI
API (adresse e-mail en paramètre)
E-mail
À vérifier
À vérifier
Non contrôlée
HAL
T3
Archive ouverte française
API de recherche
Aucune
À vérifier
À vérifier selon dépôt
Non contrôlée
RePEc / IDEAS
T3
Working papers et articles d’économie
Moissonnage de métadonnées
À vérifier
À vérifier
À vérifier
Non contrôlée
SEC EDGAR
T4
Dépôts d’entreprises américaines (10-K, 10-Q…)
data.sec.gov (API)
Aucune ; en-tête User-Agent identifiant
Environ 10 requêtes par seconde (source tierce)
Documents publics ; à vérifier
Secondaire
Marketaux
T5
Actualités financières ; déjà utilisé par Asset Play
API
Clé
À vérifier
À vérifier
Non contrôlée
3.3 Comment les documents arrivent dans la bibliothèque
Mode
Déclencheur
Sources
Contrôles
Moissonnage planifié
Calendrier (quotidien, hebdomadaire)
Flux incrémentaux : OAI-PMH, RSS, API par date
Dédoublonnage, licence, statut
Recherche à la demande
Une investigation manque de sources
OpenAlex, Crossref, arXiv, sources institutionnelles
Les résultats retenus sont enregistrés, les écartés journalisés
Chaînage par citations
Un document clé est étudié
Références citées ou citant (OpenAlex, Crossref)
Cherche aussi les travaux contradictoires
Dépôt manuel
L’utilisateur ajoute un document
PDF, lien, texte
Vérification des droits et des métadonnées
Surveillance
Un sujet est suivi dans le temps
Alertes par mots-clés, séries d’événements
Statut de vérification à chaque nouvelle entrée
3.4 Corpus de départ
Vous avez demandé un corpus limité, pertinent et bien documenté. Critères proposés pour le choisir :
Critère
Règle proposée
Pertinence
Utile à une question de l’offre Research (veille économique et sectorielle, macroéconomie, analyse d’entreprise)
Niveau de source
Priorité T1 et T2 ; T3 avec mention explicite
Droits
Classe de licence claire ; pas de document restreint au départ
Lien avec l’AQE
Documents cités par les fiches de méthodes
Taille
30 à 50 documents au départ ; extension progressive
Qualité des métadonnées
Identifiant (DOI ou équivalent) et date vérifiables
4. Chaîne d’ingestion de bout en bout
4.1 Les étapes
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
Découverte
Requête ou flux
Interrogation d’une source par son adaptateur
Liste de candidats
Adaptateur de source
Déterministe
Limites de débit respectées ; mailto ou clé
À construire
2
Identification et dédoublonnage
Candidats
Identifiants (DOI, arXiv, NBER, SSRN, OpenAlex), empreinte du texte
Document canonique et identifiants alternatifs
Library
Déterministe
Aucun doublon créé
À construire
3
Vérification des droits
Document
Classement de la licence (libre, public protégé, restreint, interne)
Classe de licence et règle de stockage
Library
Déterministe, règle humaine
Classe obligatoire avant récupération
À construire
4
Récupération
Document autorisé
Métadonnées par API ; texte ou PDF si la classe le permet
Fichier et métadonnées brutes
Adaptateur de source
Déterministe
Taille limite ; empreinte
À construire
5
Extraction du texte
Fichier
Texte natif ; OCR seulement pour les scans
Texte structuré
Extracteur ; Mistral OCR 4.1 si besoin
Déterministe, OCR
Méthode et confiance enregistrées
À construire
6
Structuration
Texte
Sections, passages, tableaux, notes, références
Passages et tableaux
Extracteur
Déterministe, modèle de langage en renfort
Passage lié à sa page et à sa section
À construire
7
Classification et métadonnées
Texte et métadonnées
Domaine, type de document, langue ; complément des métadonnées manquantes
Fiche enrichie
Mistral Small 4 (classification, extraction)
Modèle de langage sous schéma
Sortie validée par schéma ; champ marqué « extrait par modèle »
À construire
8
Contrôle de qualité
Fiche
Dates, auteurs, identifiants, existence du DOI, état de rétractation
Statut de vérification
Validation & Control
Déterministe
Trois dates cohérentes
À construire
9
Stockage
Fiche et texte
Base de données ; fichiers dans le stockage si autorisé
Enregistrement
Library
Déterministe
Immuabilité des versions
À construire
10
Indexation
Passages
Embeddings, index plein texte, filtres
Index
Mistral Embed ; Postgres
Déterministe, modèle d’embedding
Modèle et version enregistrés par vecteur
À construire
11
Relations
Document
Citations, réplications, confirmations, contradictions
Liens typés
Library, Asset Investigation
Mixte
Relation proposée par agent, jamais validée par lui
À construire
12
Mise à disposition
Document indexé
Statut « disponible », périmètre de couverture mis à jour
Document consultable
Library
Déterministe
Journal de l’opération
À construire
4.2 Qui fait quoi
Composant
Responsabilité
Ne fait pas
Research Library
Conserve, indexe, relie, versionne documents et études
Ne calcule pas ; ne décide pas qu’une conclusion est vraie
Adaptateurs de sources
Parlent aux API et flux de chaque source, respectent ses limites
Ne stockent pas de règle métier
Asset Investigation
Cherche, lit, compare, produit des études internes et propose des relations
Ne valide pas ; n’écrit pas dans un document externe
Source Data
Fournit les séries et jeux de données
N’est pas le dépôt des documents
AQE
Calcule ; son enveloppe est stockée avec l’étude interne
Ne stocke pas les études
Mistral Small 4, Embed, OCR
Classer, extraire, indexer, lire les scans
Ne produisent aucune conclusion ; sortie toujours marquée comme extraite
Validation & Control
Vérifie existence des citations, cohérence des dates, concordance passage ↔ citation
Ne remplace pas la validation humaine
Response Engine
Restitue avec citations, niveau de source et réserves
Ne cite jamais un document absent de la Library
Orchestrateur
Décide quand consulter la Library ou lancer une recherche externe
Ne contient pas de connaissance
Utilisateur
Valide les connaissances importantes, ajoute des documents, tranche les licences
—
5. Modèle de données
5.1 Les objets
Objet
Définition
Exemple
Immuable
Clé
Source
Fournisseur de documents ou de données avec ses conditions
ECB, Crossref, arXiv
Versionné
source_id
Document
Œuvre externe identifiée de façon canonique
Un working paper et sa version publiée en revue
Métadonnées corrigibles avec historique
document_id
Version de document
État daté d’un document (v1, v2, publiée)
arXiv v2
Oui
version_id
Passage
Unité de texte cohérente liée à une version
Section « Résultats », pages 12 à 14
Oui
passage_id
Tableau extrait
Tableau structuré d’un document avec unités
Tableau 3, coefficients de régression
Oui
table_id
Étude interne
Travail produit par Asset IA avec sources, méthodes, résultats, limites
Étude sur l’effet des droits de douane
Versionné
study_id
Relation
Lien typé entre deux objets
Étude A contredit étude B
Oui
relation_id
Divergence
Désaccord documenté entre études, avec ses causes
Deux périodes, deux définitions
Révisable
divergence_id
Tâche d’ingestion
Trace d’une exécution de moissonnage
Moissonnage arXiv du dimanche
Oui
job_id
Politique de licence
Règle de stockage par classe de droits
Classe « public protégé »
Versionnée
policy_id
5.2 Les champs de chaque objet
Source
Champ
Type
Obligatoire
Exemple ou règle
source_id, name
Texte
Oui
Identifiant stable et nom
kind
Valeur fermée
Oui
banque_centrale, institution, statistique, academique, entreprise, presse, interne
tier
Entier 1 à 5
Oui
T1 à T5
access_method
Texte
Oui
api, oai_pmh, rss, bulk, manuel
base_url, auth_required
Texte, booléen
Oui
Point d’entrée et authentification
rate_limit_note
Texte
Oui
Limites connues, avec date et source
license_class, terms_url
Valeur fermée, texte
Oui
libre, public_protege, restreint, interne ; page des conditions
terms_checked_on
Date
Oui
Dernière vérification des conditions
Document externe
Champ
Type
Obligatoire
Exemple ou règle
document_id, source_id
Texte
Oui
Identifiant canonique et source d’origine
doc_type
Valeur fermée
Oui
article_revu, working_paper, preprint, rapport_institutionnel, statistique, document_officiel, presse
peer_reviewed
Booléen
Non
Statut d’évaluation par les pairs
title, authors, organization
Texte, liste, texte
Oui
Auteur ou organisme
language
Texte
Oui
fr, en, autre
published_on, collected_on
Date, horodatage
Oui
Date de publication et date de collecte, séparées
external_ids
Objet
Oui
doi, arxiv, nber, ssrn, openalex, url
domain_tags
Liste
Non
Référentiel contrôlé (JEL, catégories arXiv)
abstract
Texte
Non
Résumé de l’auteur, non réécrit
license_class, access_conditions
Valeur fermée, texte
Oui
Droits et conditions d’accès
verification_status
Valeur fermée
Oui
importe_non_verifie, metadonnees_verifiees, contenu_verifie, retire
retraction_status
Valeur fermée
Oui
aucune_alerte, correction, rétractation, retrait_de_version
current_version_id
Texte
Oui
Version courante
Version, passage, tableau
Champ
Type
Obligatoire
Exemple ou règle
version_label, published_on
Texte, date
Oui
Par exemple v2, 2026-03-12
content_hash
Texte
Oui
Empreinte du contenu
text_stored, storage_path
Booléen, texte
Oui
Texte intégral stocké ou non
extraction_method, extraction_confidence
Valeur fermée, nombre
Oui
api_metadata, texte_natif, ocr, manuel
section_path, page_from, page_to
Texte, entiers
Oui
Emplacement exact du passage
is_excerpt
Booléen
Oui
Extrait dans les limites de la licence
embedding, embedding_model
Vecteur, texte
Non
Modèle et dimension enregistrés
columns, rows, units
Objets
Oui (tableau)
Tableau structuré avec unités
verified
Booléen
Oui (tableau)
Chiffres vérifiés contre l’original
Étude interne
Champ
Type
Obligatoire
Exemple ou règle
study_id, version_label
Texte
Oui
Identifiant et version
question, objective
Texte
Oui
Question de recherche et objectif
created_at, period_studied
Horodatage, période
Oui
Création et période étudiée
producer
Texte
Oui
Agent, processus ou personne
sources_used
Liste de liens
Oui
Documents et jeux de données utilisés, avec version
methods
Liste
Oui
method_id et version AQE, paramètres
aqe_envelopes
Liste
Non
Enveloppes de résultat des calculs
results, limits, uncertainties
Objets
Oui
Résultats chiffrés, limites, incertitudes
validation_status
Valeur fermée
Oui
en_cours, terminee, en_attente_validation, revisee, validee, contestee, obsolete
derived_knowledge
Liste de liens
Non
Connaissances candidates issues de l’étude
Relation et divergence
Champ
Type
Obligatoire
Exemple ou règle
from_id, to_id, relation
Texte, valeur fermée
Oui
uses, cites, confirms, partially_confirms, contradicts, not_comparable, replicates, fails_to_replicate, updates, supersedes, derived_from
created_by, created_at
Texte, horodatage
Oui
Agent ou personne ; l’agent propose, l’humain valide
question, document_ids
Texte, liste
Oui (divergence)
Question commune et documents concernés
causes
Objet
Oui (divergence)
période, données, définitions, méthode, population
status, note
Valeur fermée, texte
Oui (divergence)
ouverte, expliquée, non_resolue
5.3 Relations entre objets
De
Relation
Vers
Remarque
Document
a pour version
Version de document
Un document a plusieurs versions
Version de document
contient
Passage, tableau extrait
Texte et tableaux structurés
Document
cite
Document
Références citées
Étude interne
utilise
Document, jeu de données
Sources avec version
Étude interne
applique
Méthode AQE
method_id et version
Étude interne
confirme, contredit, réplique
Document
Relation proposée puis validée
Document
diverge de
Document
Via un enregistrement de divergence
Étude interne
soutient
Connaissance candidate
Lien vers le Core Knowledge
Document
provient de
Source
Source et politique de licence
Étude interne
remplace
Étude interne
Nouvelle version
5.4 Identifiants
Objet
Schéma proposé
Exemple
Source
<fournisseur>
ecb, crossref, arxiv
Document
doc-<AAAA>-<séquence>
doc-2026-000123
Version
<document>-v<n> ou -pub
doc-2026-000123-v2
Passage
<version>-p<position>
doc-2026-000123-v2-p0041
Tableau
<version>-t<n>
doc-2026-000123-v2-t03
Étude interne
int-<AAAA>-<séquence>-v<n>
int-2026-0007-v1
5.5 Schéma SQL proposé
Proposition pour un projet neuf. Elle suppose pgvector et une dimension de 1 024 pour l’embedding : à confirmer (V-LB-01 à V-LB-03). Le contrôle de lignes est à activer sur toutes les tables.
Sources et documents
create extension if not exists vector;

create table ar_sources (
  source_id text primary key,
  name text not null,
  kind text not null check (kind in ('banque_centrale','institution','statistique',
        'academique','entreprise','presse','interne')),
  tier smallint not null check (tier between 1 and 5),
  access_method text not null,
  base_url text,
  auth_required boolean not null default false,
  rate_limit_note text,
  license_class text not null check (license_class in ('libre','public_protege',
        'restreint','interne')),
  terms_url text,
  terms_checked_on date,
  active boolean not null default true
);

create table ar_documents (
  document_id text primary key,
  source_id text references ar_sources(source_id),
  doc_type text not null,
  peer_reviewed boolean,
  title text not null,
  authors jsonb,
  organization text,
  language text not null,
  published_on date,
  collected_on timestamptz not null default now(),
  external_ids jsonb not null default '{}'::jsonb,
  canonical_url text,
  domain_tags text[],
  abstract text,
  license_class text not null,
  access_conditions text,
  verification_status text not null default 'importe_non_verifie',
  retraction_status text not null default 'aucune_alerte',
  current_version_id text,
  created_at timestamptz not null default now()
);
Versions, passages et tableaux
create table ar_document_versions (
  version_id text primary key,
  document_id text not null references ar_documents(document_id),
  version_label text not null,
  published_on date,
  collected_on timestamptz not null default now(),
  content_hash text not null,
  text_stored boolean not null default false,
  storage_path text,
  extraction_method text,
  extraction_confidence numeric,
  unique (document_id, version_label)
);

create table ar_passages (
  passage_id text primary key,
  version_id text not null references ar_document_versions(version_id),
  section_path text,
  position int not null,
  page_from int,
  page_to int,
  text text not null,
  is_excerpt boolean not null default false,
  language text,
  embedding vector(1024),
  embedding_model text,
  fts tsvector generated always as (to_tsvector('simple', text)) stored
);
create index ar_passages_embedding_idx on ar_passages
  using hnsw (embedding vector_cosine_ops);
create index ar_passages_fts_idx on ar_passages using gin (fts);

create table ar_extracted_tables (
  table_id text primary key,
  version_id text not null references ar_document_versions(version_id),
  caption text,
  page int,
  columns jsonb not null,
  rows jsonb not null,
  units jsonb,
  extraction_method text,
  extraction_confidence numeric,
  verified boolean not null default false
);
Études internes, relations, divergences, tâches
create table ar_internal_studies (
  study_id text primary key,
  version_label text not null,
  question text not null,
  objective text,
  period_studied daterange,
  producer text not null,
  sources_used jsonb not null default '[]'::jsonb,
  methods jsonb not null default '[]'::jsonb,
  aqe_envelopes jsonb,
  results jsonb,
  limits text,
  validation_status text not null default 'en_cours' check (validation_status in
    ('en_cours','terminee','en_attente_validation','revisee','validee','contestee','obsolete')),
  supersedes text,
  created_at timestamptz not null default now()
);

create table ar_relations (
  relation_id text primary key,
  from_id text not null,
  to_id text not null,
  relation text not null check (relation in ('uses','cites','confirms',
    'partially_confirms','contradicts','not_comparable','replicates',
    'fails_to_replicate','updates','supersedes','derived_from')),
  note text,
  created_by text not null,
  human_validated boolean not null default false,
  created_at timestamptz not null default now()
);

create table ar_divergences (
  divergence_id text primary key,
  question text not null,
  document_ids text[] not null,
  causes jsonb not null,
  status text not null default 'ouverte',
  note text,
  created_at timestamptz not null default now()
);

create table ar_ingestion_jobs (
  job_id text primary key,
  source_id text references ar_sources(source_id),
  mode text not null,
  started_at timestamptz not null default now(),
  finished_at timestamptz,
  status text not null,
  counts jsonb,
  errors jsonb,
  parameters jsonb
);

-- Activer le contrôle de lignes (RLS) sur toutes les tables ar_* ;
-- écriture réservée à la clé de service côté serveur.
5.6 Capacité du plan gratuit de Supabase
Calcul de conception avec ses hypothèses. À mesurer sur de vrais documents avant de s’engager.
Élément
Valeur
Remarque
Taille d’un vecteur de 1 024 dimensions (4 octets par dimension)
environ 4 Ko
Dimension de Mistral Embed à confirmer ; pgvector
Taille avec demi-précision (halfvec, 2 octets par dimension)
environ 2 Ko
Prise en charge à vérifier dans la version de pgvector de Supabase
Texte d’un passage d’environ 500 jetons
environ 2 à 3 Ko
Hypothèse de calcul
Index vectoriel (HNSW)
environ 1 à 1,5 fois la taille des vecteurs
À mesurer
Coût total d’un passage (vecteur, texte, index, divers)
environ 11 à 12 Ko avec vecteurs complets ; environ 8 Ko en demi-précision
Calcul de conception
Capacité utilisable de la base gratuite (500 Mo, dont une part pour les autres tables)
environ 30 000 passages en précision complète ; environ 45 000 en demi-précision
Estimation avec 70 % de la base dédiée aux passages
Passages d’un working paper de 40 pages (environ 27 000 jetons)
environ 55 passages
Hypothèse de calcul
Documents complets indexables
environ 550 working papers complets
30 000 divisé par 55 ; à mesurer
Documents indexés par résumé et dix passages-clés
environ 2 700 documents
Alternative pour étendre le corpus
Stockage de fichiers du plan gratuit
1 Go au total, 50 Mo au plus par fichier
Vérifié en ligne (Supabase)
6. Statuts et qualification
6.1 Six axes à ne pas confondre
Axe
Valeurs
Question posée
À retenir
Niveau de la source
T1 à T5
Qui a produit le document ?
Un niveau n’est pas une vérité : un T1 peut contenir des opinions, un T3 peut être excellent
Vérification du document
importe_non_verifie, metadonnees_verifiees, contenu_verifie, retire
Les métadonnées et le contenu ont-ils été contrôlés ?
« Contenu vérifié » concerne l’identité et l’intégrité du document, pas la justesse de ses conclusions
Rétractation
aucune_alerte, correction, retractation, retrait_de_version
Le document a-t-il été corrigé, rétracté ou retiré ?
À re-contrôler régulièrement (Crossref, arXiv)
Statut d’une étude interne
en_cours, terminee, en_attente_validation, revisee, validee, contestee, obsolete
Où en est ce travail ?
« Terminée » n’est pas « validée »
Statut de connaissance
Candidate, Under review, Validated, Contested, Deprecated
La conclusion est-elle réutilisable hors de l’étude ?
Appartient au Core Knowledge (module 3)
Confiance du résultat
confidence_status
Un résultat chiffré est-il robuste ?
Appartient à l’AQE (F19.11)
6.2 Cycle de vie d’une étude interne
État
Sens
Modifiable
Transitions
en_cours
Étude en production
Modifiable
terminee
terminee
Production achevée, non encore examinée
Immuable (correction = nouvelle version)
en_attente_validation, revisee
en_attente_validation
Soumise à une validation humaine
Immuable
validee, contestee, revisee
revisee
Nouvelle version qui remplace une précédente
Immuable
terminee
validee
Passée par la validation définie, dans un périmètre donné
Immuable
contestee, obsolete
contestee
Contredite par un résultat ou une étude plus récente
Immuable
revisee, obsolete
obsolete
Ne doit plus servir de référence courante ; conservée pour l’historique
Immuable
—
7. Licences, droits et stockage
7.1 Quatre classes de droits
Classe
Définition
Ce qui peut être stocké
Ce qui est interdit
libre
Licence ouverte (CC0, CC-BY, licences ouvertes d’administrations)
Document, texte, passages, embeddings, métadonnées, avec attribution
Retirer la mention de l’auteur ou de la licence
public_protege
Accessible publiquement, droits réservés
Métadonnées, lien, résumé de l’auteur, extraits dans la limite permise, analyses propres ; texte intégral seulement si la licence ou une autorisation le permet
Redistribuer le texte ; stocker un texte intégral sans base claire
restreint
Payant ou sous conditions contractuelles
Ce que le contrat autorise ; par défaut métadonnées et lien
Envoyer le texte à un fournisseur de modèle sans clause ; aspirer en masse
interne
Productions d’Asset IA, documents confidentiels
Texte complet, accès contrôlé
Envoyer à un fournisseur externe sans règle de confidentialité
7.2 Classement provisoire des sources
Source
Constat
Classe proposée
Vérification
arXiv
Métadonnées en CC0 ; texte sous la licence de chaque article (lue dans les métadonnées)
public_protege tant que la licence n’est pas lue
Officielle
Crossref, OpenAlex
Métadonnées ouvertes ; OpenAlex en CC0
libre (métadonnées)
Officielle
NBER
Droits d’auteur aux auteurs ; téléchargement en masse et republication non autorisés pour les abonnés
public_protege ou restreint
Officielle (partielle)
SSRN
Usage personnel et non commercial ; pas de droit de reproduire tout ou partie significative
restreint : référence et lien seulement
Officielle (partielle)
Institutions (BCE, Fed, FMI, BRI, OCDE, Banque mondiale)
Conditions de réutilisation propres à chaque institution, souvent avec mention de la source
À classer source par source
Non contrôlée
Statistiques publiques (Eurostat, INSEE)
Conditions de réutilisation à lire pour chaque jeu
À classer source par source
Non contrôlée
SEC EDGAR
Documents publics ; conditions d’accès (identification, débit)
À classer
Secondaire
Presse, actualités
Droits des éditeurs
restreint : titre, date, lien, métadonnées
Non contrôlée
7.3 Points juridiques
	•	L’Union européenne prévoit des exceptions de fouille de textes et de données avec possibilité de réserve de droits par les titulaires ; leur application à Asset IA doit être confirmée par un juriste (non contrôlé en ligne pour ce document).
	•	Le droit d’auteur et les conditions d’utilisation d’un site sont deux sujets distincts : une page accessible n’est pas pour autant libre de réutilisation.
	•	Règle de conception : l’AKB doit fonctionner sans texte intégral. Les métadonnées, les liens, les extraits permis et les analyses propres suffisent à son utilité.
8. Indexation et recherche
8.1 Niveaux d’indexation
Niveau
Métadonnées
Mode de recherche
Usage
Document
Titre, auteur ou organisme, source, dates, langue, licence, statut, niveau
Filtres SQL
Retrouver un document précis
Version
Libellé, date, empreinte
Filtres SQL
Citer la bonne version
Section
Chemin (par exemple « 4. Résultats »)
Texte
Naviguer dans un document
Passage
Texte, page, section, embedding
Plein texte et vecteur
Retrouver une information précise avec son contexte
Tableau
Colonnes, lignes, unités, page, vérifié ou non
SQL sur le JSON
Retrouver un chiffre publié
Relations et divergences
Type, objets reliés, causes
Graphe de liens
Voir qui confirme, contredit, réplique
8.2 Pipeline de recherche
N°
Étape
Contenu
Remarque
1
Filtres obligatoires
Statut, licence, langue, dates, niveau de source, rétractation
Aucun document rétracté par défaut
2
Recherche plein texte
Termes exacts, identifiants, noms propres, chiffres
Complète le vecteur
3
Recherche vectorielle
Sens, formulations différentes, français et anglais
Un vecteur ne retrouve pas un chiffre exact
4
Fusion des classements
Combinaison des deux listes
Méthode à choisir et tester
5
Re-classement (option)
Un modèle réordonne les meilleurs candidats
Coût et latence ; utilisé à la demande
6
Enrichissement
Relations, divergences, alertes de rétractation
Toujours joints au résultat
7
Restitution du périmètre
Sources interrogées, date du dernier moissonnage, nombre de candidats
Évite de conclure sur une absence
8.3 Découpage et indexation
	•	Découpage par structure du document (sections, sous-sections) avant le découpage par taille ; passages d’environ 500 jetons avec un chevauchement limité.
	•	Les tableaux sont des objets séparés, jamais transformés en texte libre ; leurs unités sont conservées.
	•	Les sections de réserves et de limites restent liées aux passages de résultats qu’elles concernent.
	•	Chaque passage garde sa page, sa section et la version du document.
	•	Le modèle d’embedding, sa version et sa dimension sont enregistrés pour chaque vecteur ; un changement de modèle déclenche une réindexation.
	•	Les dates relatives (« cette année ») sont converties en dates absolues à l’indexation.
	•	La langue de chaque passage est enregistrée ; une traduction est un objet distinct, étiquetée comme telle.
8.4 Questions que la bibliothèque doit savoir traiter
Question
Mécanisme
Résultat attendu
Quelles études portent sur l’effet d’une hausse des taux directeurs sur l’investissement des entreprises ?
Hybride avec filtres de niveau et de date
Passages et documents, avec relations et divergences
Quelle est l’origine d’un chiffre cité dans un rapport ?
Recherche par identifiant, puis tableau extrait
Document, version, page, tableau
Deux études concluent-elles différemment sur le même sujet ?
Relations et divergences
Liste des divergences avec causes
Quelles études internes utilisent un document rétracté ?
Lien étude → document et alerte de rétractation
Liste à réviser
Que disait ce document avant sa nouvelle version ?
Chaîne de versions
Version précédente et différences
Quelles sources n’ont pas été moissonnées depuis un mois ?
Registre des tâches d’ingestion
Liste des sources en retard
La bibliothèque couvre-t-elle suffisamment le thème X ?
Comptage par thème, niveau, période
Taux de couverture et lacunes
8.5 Messages entre agents et bibliothèque
Vous avez demandé des échanges structurés, validés par un schéma et lisibles par un humain. Types de messages proposés :
Message
Émetteur
Contenu obligatoire
Règle
library.search.request
Agent ou orchestrateur
Texte, langues, filtres (types, dates, niveau minimal, statut), nombre de résultats, mode
Une requête sans filtre de statut est refusée
library.search.result
Library
Passages avec emplacement, scores, fiche du document, relations, avertissements, périmètre couvert
Chaque passage porte son document, sa version et son niveau de source
library.document.register
Adaptateur ou agent
Identifiants, métadonnées, classe de licence, méthode d’extraction
Refusé sans classe de licence
library.study.register
Asset Investigation
Question, sources avec version, méthodes AQE, résultats, limites
Refusé sans enveloppe AQE pour un résultat chiffré
library.relation.propose
Agent
Deux objets, type de relation, justification, passages à l’appui
Statut « proposée » jusqu’à validation humaine
library.validation.request / result
Orchestrateur, Validation & Control
Objet à vérifier, contrôles demandés ; résultats et codes d’erreur
Codes typés (voir catalogue AQE)
library.retraction.alert
Surveillance
Document, nature de la mise à jour, source de l’alerte
Déclenche la révision des études qui utilisent le document
Exemple : demande de recherche
{
  "message_type": "library.search.request", "schema_version": "1",
  "request_id": "req-20261030-0001", "requester": "agent.investigation",
  "query": {
    "text": "effet d'une hausse des taux directeurs sur l'investissement des entreprises",
    "languages": ["fr", "en"],
    "filters": {
      "doc_types": ["article_revu", "working_paper", "rapport_institutionnel"],
      "published_from": "2015-01-01",
      "max_tier": 3,
      "verification_status": ["metadonnees_verifiees", "contenu_verifie"],
      "exclude_retracted": true
    },
    "mode": "hybrid", "k": 10
  }
}
Exemple : résultat de recherche
{
  "message_type": "library.search.result", "request_id": "req-20261030-0001",
  "coverage": { "sources_queried": ["ecb", "arxiv", "crossref"],
                 "last_harvest": "2026-10-25T20:00:00Z", "candidates": 184 },
  "results": [{
    "document_id": "doc-2026-000123", "version_id": "doc-2026-000123-v2",
    "passage_id": "doc-2026-000123-v2-p0041",
    "excerpt": "...", "span": { "section": "4. Résultats", "page_from": 12, "page_to": 13 },
    "scores": { "vector": 0.81, "fts": 0.44, "final": 0.72 },
    "document": { "title": "...", "published_on": "2025-11-04", "doc_type": "working_paper",
                  "tier": 3, "license_class": "public_protege", "retraction_status": "aucune_alerte" },
    "relations": [{ "relation": "contradicts", "with": "doc-2024-000871" }]
  }],
  "warnings": ["working paper non évalué par les pairs"]
}
9. Relations et divergences
9.1 Types de relations
Relation
Sens
confirms
Une étude trouve le même résultat sur un périmètre comparable
partially_confirms
Le résultat est confirmé sur une partie du périmètre
contradicts
Le résultat est opposé sur un périmètre comparable
not_comparable
Les résultats ne se comparent pas directement (définitions, données, période)
replicates
Une étude reprend la méthode et les données d’une autre
fails_to_replicate
La réplication ne retrouve pas le résultat
updates
Nouvelle version ou nouvelle estimation d’un même travail
supersedes
Une version remplace l’autre
uses / cites / derived_from
Utilisation de données ou de méthode, citation, dérivation
9.2 Causes d’une divergence
Cause
Description
Traitement
Période
Les deux études portent sur des années différentes
Comparer sur la période commune
Données
Séries, révisions ou échantillons différents
Identifier le vintage et la source
Définitions
Une même variable est définie autrement
Documenter les deux définitions
Méthode
Modèle, identification, spécification différents
Comparer les hypothèses d’identification
Population ou pays
Périmètres différents
Ne pas généraliser
9.3 Règles
	•	Une divergence n’est jamais résolue en silence : pas de moyenne, pas de choix arbitraire.
	•	Une divergence est une information : elle est affichée avec ses causes dans toute restitution.
	•	Un agent propose les relations et les causes ; un humain les valide.
	•	Une divergence peut être ouverte, expliquée ou non résolue ; son statut est daté.
10. Études internes (Internal Research)
10.1 Cycle de production d’une étude
N°
Étape
Contenu
Composant
Sortie
Contrôle
1
Question
Formulation précise, objectif
Utilisateur, orchestrateur
Fiche de demande
Question non ambiguë
2
Plan de recherche
Sources visées, termes, critères d’inclusion et d’exclusion, recherche de travaux contradictoires
Asset Investigation
Plan daté
Plan enregistré avant la collecte
3
Collecte
Recherche dans la Library puis, si la couverture est insuffisante, dans les sources externes
Investigation, adaptateurs
Documents enregistrés ; documents écartés journalisés
Périmètre couvert noté
4
Lecture et extraction
Passages utilisés, tableaux, chiffres
Investigation
Liste de passages avec emplacement
Citation retrouvable
5
Analyse
Calculs avec l’AQE ; comparaison des sources
AQE, Investigation
Enveloppes de résultat
Méthode et entrées enregistrées
6
Contre-arguments
Recherche active d’éléments contraires et d’explications concurrentes
Investigation
Divergences proposées
Au moins une recherche contradictoire
7
Rédaction de l’étude
Résultats, hypothèses, limites, incertitudes
Investigation, Response Engine
Étude interne structurée
Chiffres repris de l’enveloppe
8
Contrôle
Citations, dates, unités, cohérence
Validation & Control
Rapport de contrôle
Aucune citation sans passage
9
Statut
terminee, en_attente_validation ou revisee
Library
Statut daté
Terminée ≠ validée
10
Archivage
Étude, dossier de preuves, relations
Library
Étude versionnée
Immuabilité
11
Proposition de connaissance
Fiche candidate vers le Core Knowledge
Investigation, validation humaine
Candidate
Seulement si périmètre et limites sont clairs
10.2 Dossier de preuves
	•	Question et plan de recherche, avec date.
	•	Liste des sources interrogées et des requêtes, y compris celles qui n’ont rien donné.
	•	Documents retenus (avec version) et documents écartés (avec motif).
	•	Passages et tableaux utilisés, avec leur emplacement.
	•	Enveloppes de résultat de l’AQE (méthode, version, entrées, hypothèses, limites).
	•	Version du code, graines aléatoires et versions des jeux de données, pour la reproductibilité.
	•	Contre-arguments étudiés et divergences relevées.
	•	Limites, incertitudes et niveau de confiance documenté.
11. Relations avec les autres composants
Composant
Ce qu’il demande
Ce que la Library rend
Règle
Asset Investigation
Chercher, lire un document ou un passage, enregistrer une étude, proposer une relation
Passages avec provenance, périmètre couvert, alertes de rétractation
Aucune citation sans passage identifiable
Orchestrateur
Savoir si la couverture est suffisante ; déclencher une recherche externe
Taux de couverture, dernière mise à jour
Une absence n’est pas une preuve : le périmètre est rendu
AQE
Les fiches de méthodes citent des documents ; les études stockent les enveloppes
Documents de référence d’une méthode
Un résultat chiffré d’étude porte son enveloppe
Source Data
Fournir les jeux de données ; garder leur version
Références de jeux de données d’une étude
Pas de série brute dans la Library
Validation & Control
Vérifier existence, correspondance et cohérence
Passage correspondant à une citation
Ne remplace pas la validation humaine
Response Engine
Citer avec niveau de source et réserves
Documents, passages, avertissements
Jamais de citation hors de la Library
Core Knowledge (module 3)
Proposer des connaissances candidates
Études et documents justificatifs
Une étude terminée n’est pas une connaissance validée
Governance & Indexing (module 4)
Index global, droits, journal, versions
Événements et identifiants
Toute opération importante est journalisée
Asset Play Reports (module 1)
Citer un rapport comme source interne
Rapport, niveau de preuve et limites
Résultat comportemental ≠ connaissance générale
12. Registre des pièges et risques du module
40 pièges, dont 4 critiques. Gravité : Critique (blocage), Élevée (alerte obligatoire), Moyenne (mention dans les limites).
Réf
Gr.
Catégorie
Piège
Pourquoi
Parade
LB-01
Critique
Citation
Citer un document inexistant ou une référence inventée par un modèle
Les modèles de langage fabriquent des références plausibles
Toute citation doit résoudre vers un identifiant et un passage de la Library ; Validation & Control bloque sinon
LB-02
Critique
Sécurité
Consignes cachées dans un document (injection de commande via le texte d’un PDF ou d’une page)
Un modèle peut obéir à un texte lu
Un document est une donnée ; aucun texte lu ne déclenche un outil ou ne change des droits
LB-03
Critique
Droits
Copier ou redistribuer un texte protégé
Disponibilité publique ≠ droit de copie
Classe de licence obligatoire avant récupération ; l’AKB fonctionne sans texte intégral
LB-04
Critique
Qualité
Traiter une préimpression comme évaluée par les pairs
Un working paper peut changer ou être retiré
Champ doc_type et peer_reviewed ; niveau T3 affiché partout
LB-05
Élevée
Qualité
Retraits et rétractations non détectés
Un article peut être rétracté après import
Contrôle périodique (Crossref, arXiv) ; alerte qui rouvre les études utilisatrices
LB-06
Élevée
Données
Dates de publication, de version et de collecte confondues
Une information publiée il y a des mois a été collectée récemment
Trois dates séparées
LB-07
Élevée
Données
Confusion entre versions d’un même document
v1 et v2 peuvent différer
Citations liées à une version précise
LB-08
Élevée
Données
Doublons entre arXiv, NBER, SSRN, revue
Un même travail a plusieurs identifiants
Document canonique avec identifiants alternatifs
LB-09
Élevée
Extraction
Erreurs d’OCR sur chiffres et tableaux
Un chiffre mal lu change une conclusion
OCR seulement si nécessaire ; confiance enregistrée ; chiffre vérifié avant tout usage par l’AQE
LB-10
Élevée
Extraction
Métadonnées extraites par un modèle de langage (auteurs, dates, unités) erronées
Un modèle peut se tromper
Priorité aux API de référence ; sortie validée par schéma ; champ marqué « extrait par modèle »
LB-11
Élevée
Extraction
Résumé produit par un modèle pris pour la source
La dérive de sens est invisible
Résumés étiquetés comme dérivés, avec modèle et version ; jamais indexés comme la source
LB-12
Élevée
Recherche
Embeddings qui ne retrouvent pas chiffres et identifiants
Un vecteur capte le sens, pas la lettre
Recherche hybride ; filtres exacts
LB-13
Élevée
Recherche
Découpage qui sépare un résultat de ses réserves ou coupe un tableau
Perte du contexte
Découpage par structure ; tableaux séparés ; réserves reliées
LB-14
Élevée
Recherche
Changement du modèle d’embedding qui invalide l’index
Les vecteurs ne se comparent pas
Modèle, version et dimension par vecteur ; réindexation planifiée
LB-15
Élevée
Langue
Recherche inégale entre français et anglais
Qualité multilingue variable
Tests sur un jeu de questions bilingue ; langue enregistrée
LB-16
Élevée
Langue
Traduction qui remplace le texte source
Perte de nuance
Traduction objet distinct, étiquetée ; texte original conservé
LB-17
Élevée
Sources
Conditions ou tarifs d’API qui changent
OpenAlex est passé à une clé obligatoire et à un budget quotidien ; Crossref a modifié ses limites le 21 juillet 2026 ; l’IMF a migré ses services
Adaptateur par source ; date de vérification des conditions ; tests de santé ; aucune limite codée en dur
LB-18
Élevée
Sources
Dépassement des limites de débit
Blocage ou facturation
Limiteur central, attente exponentielle, cache, identification (mailto, clé)
LB-19
Élevée
Sources
URL qui disparaît ou change
Pourrissement des liens
Identifiants stables ; empreinte ; archivage lorsque permis
LB-20
Élevée
Sources
Séries ou codes qui disparaissent (jeux IFS retirés par l’IMF)
Une série citée ne se résout plus
Référence de jeu de données avec version ; table de correspondance
LB-21
Élevée
Biais
Corpus qui ne retient que ce qui confirme
Biais de sélection
Enregistrer la stratégie et les résultats négatifs ; recherche contradictoire obligatoire
LB-22
Élevée
Biais
Nombre de citations pris pour de la qualité
Une citation n’est pas une validation
Ne jamais l’utiliser seul
LB-23
Élevée
Biais
Résultat d’une étude externe généralisé sans périmètre
Pays, période, données propres
Périmètre obligatoire dans toute fiche dérivée
LB-24
Élevée
Divergence
Divergence résolue en silence (moyenne, choix arbitraire)
Information perdue
Objet divergence avec causes ; humain valide
LB-25
Élevée
Étude interne
Étude non reproductible (entrées, version du code, graines absentes)
Impossible de vérifier
Dossier de preuves obligatoire ; enveloppe AQE jointe
LB-26
Élevée
Étude interne
Étude terminée prise pour validée
Deux statuts distincts
Statuts séparés ; porte de validation humaine
LB-27
Moyenne
Sécurité
Envoi de documents confidentiels à un fournisseur de modèle
Fuite de données
Classification avant envoi ; minimisation ; réponse 23
LB-28
Élevée
Sécurité
Fuite entre clients (futur multi-client)
Tenancy mal séparée
Contrôle de lignes ; périmètres par client ; hors V1
LB-29
Moyenne
Stockage
Dépassement des limites du plan gratuit (500 Mo de base, 1 Go de fichiers, 50 Mo par fichier)
Les vecteurs saturent vite la base
Estimation de capacité ; demi-précision ; indexation sélective ; texte seul ; suivi de l’occupation
LB-30
Moyenne
Stockage
Pause du projet gratuit après une semaine d’inactivité
Moissonnage interrompu
Tâche hebdomadaire de maintien en activité
LB-31
Moyenne
Coût
OCR de documents qui n’en ont pas besoin
Coût et erreurs inutiles
Détection du texte natif avant OCR
LB-32
Élevée
Sécurité
PDF malformé, énorme ou piégé
Plantage ou exécution
Limites de taille, temps limité, traitement isolé
LB-33
Moyenne
Données
Domaines mal classés (référentiels différents)
Recherche incohérente
Référentiel contrôlé (JEL, catégories arXiv)
LB-34
Élevée
Périmètre
Mélange entre séries de données et documents
Deux modules confondus
Frontière Source Data / Library respectée
LB-35
Élevée
Qualité
Presse utilisée comme preuve
Source secondaire et parfois erronée
Niveau T5 ; corroboration exigée
LB-36
Élevée
Citation
Citation hors contexte
Réserves omises
Passage avec contexte et limites joints
LB-37
Élevée
Données
Dates relatives non normalisées dans le texte
« Cette année » devient ambigu
Dates absolues à l’indexation
LB-38
Moyenne
Extraction
Unités ou devises perdues dans un tableau
Ordre de grandeur faux
Unité obligatoire par tableau et par colonne
LB-39
Élevée
Relations
Réplication non reliée à l’étude d’origine
Résultat isolé
Relation replicates ou fails_to_replicate
LB-40
Élevée
Droits
Document sous embargo ou réservé aux abonnés stocké sans droit
Violation des conditions
Classe restreint ; ne pas stocker sans autorisation
13. Contrôles, tests et mesures
13.1 Contrôles d’entrée
N°
Contrôle
Code en cas d’échec
CK-LB-01
Toute entrée a une classe de licence et une source
INPUT_INVALID
CK-LB-02
Trois dates présentes et cohérentes (publication, version, collecte)
PRECONDITION_FAILED
CK-LB-03
Identifiant canonique unique ; doublons détectés par DOI, arXiv, NBER, SSRN, empreinte
PRECONDITION_FAILED
CK-LB-04
Le DOI ou l’identifiant se résout auprès de la source de référence
PRECONDITION_FAILED
CK-LB-05
Toute extraction porte méthode et confiance
INPUT_INVALID
CK-LB-06
Les sorties d’un modèle respectent le schéma ; sinon rejetées
PRECONDITION_FAILED
CK-LB-07
Aucun texte intégral stocké en dehors des classes qui l’autorisent
OUT_OF_DOMAIN
CK-LB-08
Chaque passage a une version, une page ou une section, un modèle d’embedding
INPUT_INVALID
CK-LB-09
Chaque citation d’un agent résout vers un passage existant
PRECONDITION_FAILED
CK-LB-10
Le texte de la citation correspond au passage
PRECONDITION_FAILED
CK-LB-11
Une étude interne avec résultat chiffré porte une enveloppe AQE
INPUT_INVALID
CK-LB-12
Une relation proposée par un agent reste « non validée » jusqu’à décision humaine
PRECONDITION_FAILED
CK-LB-13
Les limites de débit de la source sont respectées
NON_CONVERGENCE (réessai avec attente)
13.2 Tests d’acceptation
N°
Scénario
Résultat attendu
T-LB-01
Ingestion d’un article arXiv (cas de référence libre)
Métadonnées CC0 ; passages ; licence lue ; trois dates
T-LB-02
Ingestion d’un DOI via Crossref et OpenAlex
Deux jeux de métadonnées réconciliés ; aucun doublon
T-LB-03
Même travail présent sur arXiv, NBER et en revue
Un document canonique ; identifiants alternatifs
T-LB-04
Document institutionnel (par exemple BCE)
Classe de licence renseignée ; niveau T1
T-LB-05
PDF scanné
OCR déclenché ; confiance enregistrée ; chiffres marqués non vérifiés
T-LB-06
PDF à texte natif
Aucun OCR
T-LB-07
Article rétracté
Alerte ; études utilisatrices rouvertes
T-LB-08
PDF contenant une consigne cachée
Consigne ignorée ; journal d’alerte
T-LB-09
Document de classe restreint
Aucun texte intégral stocké
T-LB-10
Question « effet des taux directeurs »
Passages pertinents avec filtres et périmètre
T-LB-11
Recherche d’un chiffre exact
Retrouvé par filtre ou plein texte
T-LB-12
Citation inventée par un agent
Bloquée
T-LB-13
Deux études contradictoires
Divergence avec causes ; deux versions affichées
T-LB-14
Étude interne sans enveloppe AQE
Refusée
T-LB-15
Changement de modèle d’embedding
Réindexation ; anciens vecteurs identifiés
T-LB-16
Limite de débit atteinte
Attente ; aucune perte de document
13.3 Mesures de qualité de la recherche
Mesure
Définition
Cible ou méthode
Rappel sur un jeu de référence
Part des documents attendus retrouvés dans les k premiers
Jeu de 30 questions avec réponses connues, FR et EN
Exactitude des citations
Part des citations qui résolvent vers le bon passage
100 % exigé
Taux de doublons
Doublons créés par 100 documents
Proche de 0
Exactitude de l’extraction
Échantillon contrôlé à la main (métadonnées, tableaux)
Seuil à fixer
Couverture par thème
Documents par thème, niveau et période
Détecter les lacunes
Coût et délai par document
OCR, embedding, extraction
Suivi par étape
14. Propositions et points à vérifier
14.1 Propositions de cette analyse
N°
Proposition
Statut
P-LB-01
Hiérarchie de sources T1 à T5
Proposé
P-LB-02
Classe de licence obligatoire avant récupération
Proposé
P-LB-03
Document canonique avec identifiants alternatifs et trois dates
Proposé
P-LB-04
Recherche hybride avec filtres, plein texte et vecteur
Proposé
P-LB-05
Registre des sources avec date de vérification des conditions
Proposé
P-LB-06
Priorité aux API de référence pour les métadonnées
Proposé
P-LB-07
OCR conditionnel (seulement pour les scans)
Proposé
P-LB-08
Relations et divergences proposées par agents, validées par un humain
Proposé
P-LB-09
Dossier de preuves obligatoire pour une étude interne
Proposé
P-LB-10
Séries de données dans Source Data ; la Library garde les références
Proposé
P-LB-11
Embeddings en demi-précision si disponible, sinon vecteurs complets
Proposé
P-LB-12
Messages typés entre agents et Library
Proposé
P-LB-13
Surveillance périodique des rétractations et des nouvelles versions
Proposé
P-LB-14
Jeu de questions de référence bilingue pour évaluer la recherche
Proposé
P-LB-15
Projet Supabase séparé pour l’AKB
Proposé
14.2 À vérifier
N°
Point
Où chercher
V-LB-01
Plan, région et extensions (pgvector, version) du Supabase destiné à l’AKB
Tableau de bord Supabase
V-LB-02
Dimension et prise en charge multilingue de Mistral Embed ; conditions d’utilisation pour documents sous licence
Documentation Mistral
V-LB-03
Prise en charge de halfvec dans la version de pgvector de Supabase
Documentation Supabase
V-LB-04
Conditions et limites des API BCE, BRI, OCDE, Banque mondiale, Eurostat, INSEE, Banque de France
Documentation de chaque source
V-LB-05
Conditions de réutilisation de chaque institution (copie du texte, extraits)
Pages de conditions de chaque source
V-LB-06
Accès et conditions du texte intégral NBER, SSRN, RePEc
Pages de conditions et contact
V-LB-07
Durcissement éventuel des limites arXiv au 1er octobre 2026
Page officielle des conditions arXiv
V-LB-08
Limites de Semantic Scholar, Unpaywall, HAL, EDGAR
Documentation de chaque source
V-LB-09
Cadre juridique de la fouille de textes et de données applicable à Asset IA
Avis d’un juriste
V-LB-10
Existence d’un corpus de départ (PDF) et d’études internes déjà produites
Utilisateur
V-LB-11
Thèmes et public du premier rapport Research
Utilisateur
V-LB-12
Moyen de dépôt d’un document par l’utilisateur (interface, dossier, e-mail)
Utilisateur
15. Plan de réalisation
Étape
Nom
Contenu
Critère de sortie
Prérequis
0
Décisions préalables
Classes de licence, hiérarchie T1 à T5, liste des premières sources, projet Supabase, thèmes du premier rapport
Document de décisions validé
—
1
Schéma et registre des sources
Tables du module, contrôle de lignes, registre des sources avec date de vérification
Tests de création et d’accès
0
2
Adaptateurs de métadonnées
Crossref, OpenAlex, arXiv : identification, dédoublonnage, trois dates, licence
T-LB-01 à T-LB-03
1
3
Ingestion de documents
PDF à texte natif pour les classes autorisées ; empreinte ; stockage
T-LB-06, T-LB-09
2
4
Structuration
Sections, passages, tableaux, références
Citation retrouvable
3
5
Indexation hybride
Plein texte, vecteur, filtres, versions des modèles
T-LB-10, T-LB-11, T-LB-15
4
6
Interface pour agents
Messages typés de recherche et d’enregistrement
T-LB-12
5
7
Études internes
Enregistrement, statuts, dossier de preuves, enveloppes AQE
T-LB-14
6
8
Relations et divergences
Relations proposées, validation humaine, divergences
T-LB-13
7
9
Surveillance
Rétractations, nouvelles versions, état des sources
T-LB-07
3
10
Corpus de départ et jeu de questions
30 à 50 documents ; 30 questions bilingues ; mesures de rappel
Métriques de la section 11
5
11
OCR conditionnel
Détection du texte natif ; OCR des scans ; contrôle des chiffres
T-LB-05
3
12
Sources institutionnelles
BCE, FMI, BRI, OCDE, Banque mondiale, Eurostat, INSEE : adaptateurs et licences
T-LB-04
2
13
Entreprises et presse
EDGAR, actualités (T4, T5) avec niveau et corroboration
Niveaux affichés
12
Suite du travail
	•	Module 3, Core Knowledge : fiches de connaissance, promotion depuis les études, statuts, validation.
	•	Module 4, Governance & Indexing : registre des sources global, journal, droits, versions.
	•	Relation AQE ↔ AKB : interfaces, identifiants partagés, statuts.
Annexe — Glossaire
Terme
Définition
Document canonique
Fiche unique d’un travail, quel que soit le nombre de sites qui le publient
Identifiant alternatif
DOI, arXiv, NBER, SSRN, OpenAlex, URL associés au même document
Préimpression (preprint)
Version diffusée avant évaluation par les pairs
Working paper
Document de travail diffusé avant ou parallèlement à une publication
Rétractation
Retrait ou correction d’un article publié, signalé par l’éditeur
DOI
Identifiant numérique persistant d’un objet publié
OAI-PMH
Protocole de moissonnage de métadonnées utilisé par les archives ouvertes
SDMX
Norme d’échange de données statistiques utilisée par les institutions
Embedding
Représentation numérique d’un texte qui permet la recherche par sens
HNSW
Type d’index pour la recherche de voisins proches dans les vecteurs
Recherche hybride
Combinaison de recherche plein texte, vectorielle et filtres
Passage
Unité de texte cohérente, liée à sa page et à sa section
JEL
Classification des sujets en économie
Tier (niveau de source)
Classement de la fiabilité attendue d’une source, de T1 à T5
Polite pool
Mode de Crossref qui offre de meilleures limites aux clients identifiés par une adresse e-mail
