Extrait texte du guide maître Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `registre-v.json`, `ecarts.json`.


# Partie 6 — Contrats de données

Partie 6 — Contrats de données

Cette partie réunit les formats exacts que les composants échangent et les tables qui les stockent. Elle complète les schémas déjà présents dans les modules (ar_, ck_, gov_) par ce qui manquait : tables du module 1, registre des méthodes AQE, Source Data.

6.1 Enveloppe de résultat (JSON Schema)

Schéma proposé, à enregistrer dans contracts/result_envelope.v1.json. Il suit les champs de la partie 5.3. Un résultat ou une erreur doit être présent.

{

  "$schema": "https://json-schema.org/draft/2020-12/schema",

  "$id": "contracts/result_envelope.v1.json",

  "title": "ResultEnvelope",

  "type": "object",

  "required": ["schema_version","method_id","method_version","inputs_used","assumptions",

               "checks","warnings","limitations","alternatives","robustness",

               "confidence_status","run_id","task_id","data_class"],

  "anyOf": [ {"required": ["result"]}, {"required": ["error"]} ],

  "properties": {

    "schema_version": {"const": "1"},

    "method_id": {"type": "string"},

    "method_version": {"type": "string"},

    "knowledge_ref": {"type": "object",

      "required": ["key","version","status_at_run"],

      "properties": {"key": {"type":"string"}, "version": {"type":"string"},

        "status_at_run": {"enum": ["none","candidate","under_review","validated",

                                   "contested","deprecated","rejected"]}}},

    "result": {"type": "object", "required": ["unit"],

      "properties": {"value": {}, "unit": {"type": "string"}}},

    "inputs_used": {"type": "array", "items": {"type": "object",

      "required": ["object_id","version","as_of"],

      "properties": {"object_id": {"type":"string"}, "version": {"type":"string"},

        "hash": {"type":"string"}, "source": {"type":"string"}, "as_of": {"type":"string"}}}},

    "parameters_used": {"type": "array", "items": {"type": "object",

      "required": ["ck_key","version"],

      "properties": {"ck_key": {"type":"string"}, "version": {"type":"string"}, "value": {}}}},

    "assumptions": {"type": "array", "items": {"type": "object",

      "required": ["text","verified"],

      "properties": {"text": {"type":"string"}, "verified": {"type":"boolean"}}}},

    "checks": {"type": "array", "items": {"type": "object",

      "required": ["check_id","outcome"],

      "properties": {"check_id": {"type":"string"},

        "outcome": {"enum": ["passed","failed","not_applicable"]}}}},

    "warnings": {"type": "array", "items": {"type": "string"}},

    "limitations": {"type": "array", "items": {"type": "string"}},

    "alternatives": {"type": "array", "items": {"type": "object",

      "required": ["method_id","reason"]}},

    "trace": {"type": "array"},

    "robustness": {"type": "object"},

    "confidence_status": {"type": "object", "required": ["status","components"],

      "properties": {"status": {"enum": ["eleve","moyen","faible","non_calculable"]},

                     "components": {"type": "object"}}},

    "run_id": {"type": "string"}, "manifest_id": {"type": "string"},

    "task_id": {"type": "string"},

    "data_class": {"enum": ["public","interne","confidentiel","donnees_joueurs"]},

    "error": {"type": "object", "required": ["code","cause"],

      "properties": {"code": {"enum": ["INPUT_INVALID","PRECONDITION_FAILED",

          "INSUFFICIENT_DATA","NON_CONVERGENCE","OUT_OF_DOMAIN","AMBIGUOUS_INPUT"]},

        "cause": {"type":"string"}, "alternative": {"type":"string"}}}

  }

}

6.2 Message générique

{

  "message_type": "knowledge.get",        // espace.nom.sens

  "schema_version": "1",

  "message_id": "msg-20261102-000931",

  "task_id": "task-0041", "run_id": "run-20261102-000412",

  "sent_at": "2026-11-02T09:30:00Z",      // UTC

  "sender": "orchestrator",

  "payload": { }                          // schéma propre au type de message

}

Tout message est validé en entrée et en sortie ; un message invalide est refusé avec INPUT_INVALID.

Aucun chiffre ne circule en texte libre : les champs de commentaire sont séparés et marqués comme interprétation.

La version de schéma accompagne chaque message ; un changement incompatible crée une nouvelle version.

6.3 Catalogue des messages

Message

Émetteur

Contenu obligatoire

Origine

orchestrator.task.create / status

Interface, orchestrateur

Demande, mode, contexte ; état d’avancement

Guide 1.3

aqe.compute.request / result

Orchestrateur, AQE

Question, objets de données, mode ; enveloppe de résultat

Guide 5.4

sourcedata.dataset.request / result

Orchestrateur, Source Data

Série demandée, date de référence ; dataset_ref, as_of, empreinte

Guide 5.9

validation.check.request / result

Orchestrateur, Validation & Control

Objet à vérifier, contrôles ; résultat et code d’erreur

M4 12

response.render.request / result

Orchestrateur, Response Engine

Résultats avec statuts, preuves, limites ; rendu

Guide 1.2

library.search.request / result

Agent, Library

Texte, langues, filtres ; passages, périmètre couvert

M2 8.5

library.document.register

Adaptateur, agent

Identifiants, métadonnées, classe de licence, méthode d’extraction

M2 8.5

library.study.register

Investigation

Question, sources avec version, méthodes, résultats, limites

M2 8.5

library.relation.propose

Agent

Deux objets, relation, justification

M2 8.5

library.validation.request / result

Orchestrateur, Validation & Control

Objet, contrôles ; résultats

M2 8.5

library.retraction.alert

Surveillance

Document, nature de la mise à jour

M2 8.5

knowledge.get

Agent, orchestrateur

Clé canonique, version, éléments demandés

M3 9.2

knowledge.search

Agent

Texte, langues, types, domaine, statuts acceptés

M3 9.2

knowledge.propose

Agent, humain

Fiche complète du type, preuves avec versions

M3 9.2

knowledge.review.assign / decision

Core Knowledge, relecteur

Fiche, relecteur ; checklist et décision

M3 9.2

knowledge.contest / deprecate

Agent ou humain

Fiche, preuves contraires ; motif et remplaçant

M3 9.2

knowledge.revalidation.alert

Surveillance

Fiche, déclencheur, priorité

M3 9.2

gov.object.register

Module d’origine

Identifiant, module, type, version, classe de données

M4 14

gov.relation.create

Composant autorisé

Deux objets, relation, auteur

M4 14

gov.run.start / finish

Tout composant

Composant, modèle, skill, entrées, sorties, coût, statut

M4 14

gov.event.log

Tout composant

Acteur, action, objet, détails

M4 14

gov.manifest.create

Orchestrateur

Tâche, date de référence, objets, modèles, méthodes

M4 14

gov.access.check

Composant

Acteur, objet, action

M4 14

gov.external_call.guard

Garde

Fournisseur, classes des entrées

M4 14

gov.forecast.record / outcome

AQE, Source Data

Prévision complète ; valeur observée

M4 14

gov.source.health

Surveillance

Source, état, dernier succès

M4 14

gov.index.reindex

Surveillance

Index, motif

M4 14

6.4 Codes d’erreur

Code

Quand

Réponse attendue

Nouvelle tentative

Exemple

INPUT_INVALID

Entrée hors type, unité, bornes ou format

Corriger l’entrée

Non, sans correction

Identifiant au mauvais préfixe

PRECONDITION_FAILED

Une hypothèse bloquante échoue

Méthode alternative proposée

Non

Racine unitaire non écartée

INSUFFICIENT_DATA

Échantillon ou historique trop court

Méthode moins exigeante ou intervalle élargi

Après ajout de données

GARCH sur moins d’observations que le seuil

NON_CONVERGENCE

Solveur, YTM, vol implicite, MCMC non convergés

Autre solveur, bornes, multi-start

Oui, borné

Limite de débit d’une API (attente)

OUT_OF_DOMAIN

Hors domaine de validité

Refus avec borne de plausibilité citée

Non

Gordon avec g supérieur ou égal à r ; constante expirée

AMBIGUOUS_INPUT

Entrée interprétable de plusieurs façons

Demander la précision ; aucun défaut silencieux

Après précision

Base de jours non précisée

6.5 Carte des tables et schémas manquants

Module

Préfixe

Tables

Définition

Module 4

gov_

gov_objects, gov_relations, gov_runs, gov_event_log, gov_manifests, gov_forecasts, gov_forecast_outcomes, gov_sources, gov_skills, gov_embedding_models

M4 section 13

Module 1

ap_

ap_snapshots, ap_protocols, ap_studies, ap_reports, ap_results, ap_renders, ap_checks, ap_deliveries, ap_backlog

Ci-dessous

Module 2

ar_

ar_sources (ou gov_sources), ar_documents, ar_document_versions, ar_passages, ar_extracted_tables, ar_internal_studies, ar_relations, ar_divergences, ar_ingestion_jobs

M2 section 5.5

Module 3

ck_

ck_items, ck_item_versions, ck_evidence, ck_reviews, ck_relations, ck_aliases, ck_revalidation_queue

M3 section 8.3

AQE

aqe.

aqe.methods, aqe.preconditions

Ci-dessous

Source Data

sd_

sd_datasets, sd_snapshots

Ci-dessous

Doublon à trancher : ar_sources et gov_sources. Recommandation : un seul registre (gov_sources) référencé par la Library et Source Data.

Module 1 : tables ap_*

create table ap_snapshots (

  snapshot_id text primary key,

  taken_at timestamptz not null,

  period_start date not null,

  period_end date not null,

  counts jsonb not null,

  excluded jsonb not null default '[]'::jsonb,

  content_hash text not null,

  producer text

);

create table ap_protocols (

  protocol_id text primary key,

  parameters jsonb not null,

  valid_from date not null

);

create table ap_studies (

  study_id text primary key,

  snapshot_id text not null references ap_snapshots(snapshot_id),

  kind text not null,

  method text not null,

  parameters jsonb not null,

  unit text not null,

  results jsonb not null,

  computed_at timestamptz not null

);

create table ap_reports (

  report_id text primary key,

  report_type text not null,

  version_label text not null,

  structure_version text not null,

  kind text not null check (kind in ('essai','publie')),

  status text not null check (status in ('brouillon','essai','publie',

    'remplace','retire')),

  snapshot_id text not null references ap_snapshots(snapshot_id),

  reference_report_id text references ap_reports(report_id),

  protocol_id text not null references ap_protocols(protocol_id),

  language text not null default 'fr',

  created_at timestamptz not null default now(),

  sent_at timestamptz,

  supersedes text references ap_reports(report_id),

  content_hash text not null,

  report_json jsonb not null

);

create table ap_results (

  result_id text primary key,

  report_id text not null references ap_reports(report_id),

  study_id text references ap_studies(study_id),

  key text not null,

  statement text not null,

  value jsonb,

  unit text not null,

  level text not null check (level in ('etabli','indicatif','non_etabli')),

  n integer,

  reason text,

  allowed_reading text not null,

  forbidden_reading text not null

);

create table ap_renders (

  render_id text primary key,

  report_id text not null references ap_reports(report_id),

  format text not null check (format in ('texte','html')),

  content text not null,

  content_hash text not null

);

create table ap_checks (

  check_id text primary key,

  report_id text not null references ap_reports(report_id),

  performed_at timestamptz not null,

  performed_by text not null,

  scope jsonb not null,

  tolerance numeric,

  deviations jsonb,

  outcome text not null

);

create table ap_deliveries (

  delivery_id text primary key,

  report_id text not null references ap_reports(report_id),

  channel text not null,

  scheduled_for timestamptz,

  sent_at timestamptz,

  status text not null

);

create table ap_backlog (

  backlog_id text primary key,

  item text not null,

  needed_for text[],

  status text not null default 'a_collecter'

);

-- Dépôt en création seule : aucune mise à jour de ap_reports après publication

-- (déclencheur à écrire) ; RLS sur toutes les tables.

AQE : registre des méthodes

create schema if not exists aqe;

create table aqe.methods (

  method_id text not null,

  method_version text not null,

  family text not null,

  ck_key text,                      -- clé de fiche (FK vers ck_items si même base)

  ck_version text,

  implementation_status text not null check (implementation_status in

    ('specifie','implemente','verifie')),

  code_ref text,

  golden_tests_hash text,

  updated_at timestamptz not null default now(),

  primary key (method_id, method_version)

);

create table aqe.preconditions (

  precondition_id text primary key,

  method_id text not null,

  test_id text not null,            -- test du registre de préconditions (F10.4)

  blocking boolean not null default true,

  failure_code text not null,

  description text not null

);

Source Data : jeux de données et instantanés

create table sd_datasets (

  dataset_id text primary key,

  source_id text not null,          -- référence au registre des sources

  series_ref text not null,

  frequency text,

  unit text not null,

  currency text

);

create table sd_snapshots (

  snapshot_id text primary key,

  dataset_id text not null references sd_datasets(dataset_id),

  as_of timestamptz not null,

  retrieved_at timestamptz not null default now(),

  content_hash text not null,

  storage_path text,

  quality jsonb

);
