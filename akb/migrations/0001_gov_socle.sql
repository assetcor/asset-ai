-- Socle de gouvernance. Module 4, section 13.
-- Le service applique les règles avant l'insertion.
-- V-GV-06 : ces déclencheurs sont écrits ; leur prise en charge par l'hébergeur
-- reste à vérifier au moment d'appliquer la migration.
-- Le rôle service_role de Supabase contourne le contrôle de lignes.
-- Les politiques ferment les rôles client. Plan et région : ADR-0001 et ADR-0002.

create function gov_append_only()
returns trigger
language plpgsql
as $$
begin
  if tg_op <> 'INSERT' then
    raise exception 'OUT_OF_DOMAIN objet immuable';
  end if;
  if new.row_hash is null or new.prev_hash is null then
    raise exception 'PRECONDITION_FAILED empreinte absente';
  end if;
  return new;
end;
$$;

create table gov_objects (
  object_id text primary key,
  module text not null check (module in ('asset_play','library','knowledge',
    'governance','aqe','source_data')),
  object_type text not null,
  status text,
  version_label text,
  data_class text not null default 'interne' check (data_class in ('public','interne',
    'confidentiel','donnees_joueurs')),
  created_at timestamptz not null default now()
);
-- Provenance (source, exécution ou auteur) : exigée par le service et écrite
-- dans gov_event_log. La section 13 ne donne pas de colonne. Ne pas en ajouter
-- sans décision.

create table gov_relations (
  relation_id text primary key,
  from_id text not null references gov_objects(object_id),
  to_id text not null references gov_objects(object_id),
  relation text not null check (relation in ('uses','cites','derived_from',
    'supports','contradicts','supersedes','produced_by','computed_with',
    'reviewed_in','part_of')),
  created_by text not null,
  created_at timestamptz not null default now()
);

create table gov_runs (
  run_id text primary key,
  task_id text,
  component text not null,
  model text,
  model_version text,
  skill_id text,
  skill_version text,
  inputs jsonb not null default '[]'::jsonb,
  outputs jsonb not null default '[]'::jsonb,
  tokens_in int,
  tokens_out int,
  cost_usd numeric,
  started_at timestamptz not null default now(),
  finished_at timestamptz,
  status text not null,
  error_code text check (error_code is null or error_code in (
    'INPUT_INVALID','PRECONDITION_FAILED','INSUFFICIENT_DATA',
    'NON_CONVERGENCE','OUT_OF_DOMAIN','AMBIGUOUS_INPUT'))
);

create table gov_event_log (
  event_id bigserial primary key,
  occurred_at timestamptz not null default now(),
  actor text not null,
  action text not null,
  object_id text,
  details jsonb,
  prev_hash text,
  row_hash text
);

create trigger gov_event_log_append_only
  before insert or update or delete on gov_event_log
  for each row execute procedure gov_append_only();

create table gov_manifests (
  manifest_id text primary key,
  task_id text,
  as_of timestamptz not null,
  items jsonb not null,
  models jsonb,
  methods jsonb,
  skills jsonb,
  created_at timestamptz not null default now()
);

create table gov_forecasts (
  forecast_id text primary key,
  made_at timestamptz not null default now(),
  target text not null,
  variable_definition text not null,
  horizon_hours int not null,
  due_at timestamptz not null,
  prediction_kind text not null check (prediction_kind in ('valeur','intervalle',
    'probabilite','signal')),
  prediction jsonb not null,
  baseline jsonb not null,
  method_refs jsonb not null,
  inputs_manifest_id text references gov_manifests(manifest_id),
  model_info jsonb,
  limits text,
  created_by text not null,
  prev_hash text,
  row_hash text
);

create trigger gov_forecasts_append_only
  before insert or update or delete on gov_forecasts
  for each row execute procedure gov_append_only();

create table gov_forecast_outcomes (
  forecast_id text primary key references gov_forecasts(forecast_id),
  observed_at timestamptz not null,
  observed jsonb not null,
  data_source jsonb not null,
  evaluation jsonb,
  evaluated_with jsonb
);

create table gov_sources (
  source_id text primary key,
  name text not null,
  provider_kind text not null check (provider_kind in (
    'documents','donnees','actualites','interne')),
  tier smallint check (tier between 1 and 5),
  access_method text not null check (access_method in (
    'api','oai_pmh','rss','bulk','manuel')),
  base_url text,
  auth_required boolean not null default false,
  key_ref text,
  rate_limit_note text,
  license_class text not null check (license_class in (
    'libre','public_protege','restreint','interne')),
  terms_url text,
  terms_checked_on date,
  health_status text check (health_status is null or health_status in (
    'ok','degrade','en_panne')),
  last_success_at timestamptz
);

create table gov_skills (
  skill_id text not null,
  version_label text not null,
  purpose text not null,
  audience text not null check (audience in ('ia_de_code','agent_runtime')),
  allowed_tools text[] not null default '{}',
  model_tier text,
  references_keys text[],
  owner text not null,
  status text not null default 'actif',
  path text not null,
  content_hash text not null,
  primary key (skill_id, version_label)
);

create table gov_embedding_models (
  embedding_model_id text primary key,
  provider text not null,
  model text not null,
  dimension int not null,
  registered_on date not null default current_date,
  active boolean not null default true,
  notes text
);

alter table gov_objects enable row level security;
alter table gov_objects force row level security;
create policy gov_objects_no_client on gov_objects
  for all to anon, authenticated using (false) with check (false);

alter table gov_relations enable row level security;
alter table gov_relations force row level security;
create policy gov_relations_no_client on gov_relations
  for all to anon, authenticated using (false) with check (false);

alter table gov_runs enable row level security;
alter table gov_runs force row level security;
create policy gov_runs_no_client on gov_runs
  for all to anon, authenticated using (false) with check (false);

alter table gov_event_log enable row level security;
alter table gov_event_log force row level security;
create policy gov_event_log_no_client on gov_event_log
  for all to anon, authenticated using (false) with check (false);

alter table gov_manifests enable row level security;
alter table gov_manifests force row level security;
create policy gov_manifests_no_client on gov_manifests
  for all to anon, authenticated using (false) with check (false);

alter table gov_forecasts enable row level security;
alter table gov_forecasts force row level security;
create policy gov_forecasts_no_client on gov_forecasts
  for all to anon, authenticated using (false) with check (false);

alter table gov_forecast_outcomes enable row level security;
alter table gov_forecast_outcomes force row level security;
create policy gov_forecast_outcomes_no_client on gov_forecast_outcomes
  for all to anon, authenticated using (false) with check (false);

alter table gov_sources enable row level security;
alter table gov_sources force row level security;
create policy gov_sources_no_client on gov_sources
  for all to anon, authenticated using (false) with check (false);

alter table gov_skills enable row level security;
alter table gov_skills force row level security;
create policy gov_skills_no_client on gov_skills
  for all to anon, authenticated using (false) with check (false);

alter table gov_embedding_models enable row level security;
alter table gov_embedding_models force row level security;
create policy gov_embedding_models_no_client on gov_embedding_models
  for all to anon, authenticated using (false) with check (false);
