-- Module 1 : rapports Asset Play. Dépôt en création seule.
-- Aucune table du jeu n'est lue ici. Pas de données de joueurs.

create schema if not exists ap;

create function ap_append_only()
returns trigger
language plpgsql
as $$
begin
  if tg_op <> 'INSERT' then
    raise exception 'OUT_OF_DOMAIN objet immuable';
  end if;
  return new;
end;
$$;

create table ap.snapshots (
  snapshot_id text primary key,
  taken_at timestamptz not null,
  period_start date,
  period_end date,
  counts jsonb not null,
  excluded jsonb not null default '[]'::jsonb,
  hash text not null,
  created_at timestamptz not null default timezone('utc', now())
);

create table ap.protocols (
  protocol_id text primary key,
  parameters jsonb not null,
  valid_from timestamptz not null,
  created_at timestamptz not null default timezone('utc', now())
);

create table ap.studies (
  study_id text primary key,
  snapshot_id text not null references ap.snapshots(snapshot_id),
  kind text not null check (kind in (
    'decisions','temps','population','lots','apres_lot','durees',
    'instantane','cours','groupes','banc_capital','banc_prix')),
  method text not null,
  parameters jsonb not null,
  unit text not null check (unit in (
    'trade','sujet','couple','lot','portefeuille','rapport','groupe')),
  results jsonb not null,
  computed_at timestamptz not null
);

create table ap.results (
  result_id text primary key,
  study_id text not null references ap.studies(study_id),
  key text not null,
  statement text not null,
  value jsonb,
  unit text not null,
  level text not null check (level in ('etabli','indicatif','non_etabli')),
  n int not null,
  reason text,
  allowed_reading text not null,
  forbidden_reading text not null
);

create table ap.reports (
  report_id text primary key,
  type text not null check (type = 'AAI'),
  version_label text not null,
  structure_version text not null,
  kind text not null check (kind in ('essai','publie')),
  status text not null check (status in ('brouillon','essai','publie','remplace','retire')),
  snapshot_id text not null references ap.snapshots(snapshot_id),
  reference_report_id text references ap.reports(report_id),
  protocol_id text not null references ap.protocols(protocol_id),
  language text not null check (language in ('fr','en')),
  body jsonb not null,
  created_at timestamptz not null,
  sent_at timestamptz,
  hash text not null unique
);

create table ap.renders (
  render_id text primary key,
  report_id text not null references ap.reports(report_id),
  format text not null check (format in ('html','texte','json')),
  content text,
  hash text not null
);

create table ap.checks (
  check_id text primary key,
  report_id text not null references ap.reports(report_id),
  performed_at timestamptz not null,
  performed_by text not null,
  scope jsonb not null,
  tolerance text,
  deviations jsonb not null,
  outcome text not null check (outcome in ('passe','echoue','non_applicable'))
);

create table ap.deliveries (
  delivery_id text primary key,
  report_id text not null references ap.reports(report_id),
  channel text not null,
  scheduled_for timestamptz,
  sent_at timestamptz,
  status text not null check (status in ('pending','sent','failed','skipped'))
);

create table ap.backlog (
  backlog_id text primary key,
  item text not null,
  needed_for text not null,
  status text not null check (status in ('ouvert','en_cours','clos'))
);

create table ap.links (
  link_id text primary key,
  from_id text not null,
  to_id text not null,
  relation text not null check (relation in (
    'uses','contains','computed_by','references','supersedes','rendered_as',
    'checked_by','sent_by','applies','supports','lacks'))
);

create trigger ap_protocols_append_only
  before insert or update or delete on ap.protocols
  for each row execute procedure ap_append_only();
create trigger ap_snapshots_append_only
  before insert or update or delete on ap.snapshots
  for each row execute procedure ap_append_only();
create trigger ap_studies_append_only
  before insert or update or delete on ap.studies
  for each row execute procedure ap_append_only();
create trigger ap_results_append_only
  before insert or update or delete on ap.results
  for each row execute procedure ap_append_only();
create trigger ap_reports_append_only
  before insert or update or delete on ap.reports
  for each row execute procedure ap_append_only();
create trigger ap_renders_append_only
  before insert or update or delete on ap.renders
  for each row execute procedure ap_append_only();
create trigger ap_checks_append_only
  before insert or update or delete on ap.checks
  for each row execute procedure ap_append_only();
create trigger ap_deliveries_append_only
  before insert or update or delete on ap.deliveries
  for each row execute procedure ap_append_only();
create trigger ap_links_append_only
  before insert or update or delete on ap.links
  for each row execute procedure ap_append_only();

alter table ap.snapshots enable row level security;
alter table ap.snapshots force row level security;
create policy ap_snapshots_no_client on ap.snapshots
  for all to anon, authenticated using (false) with check (false);

alter table ap.protocols enable row level security;
alter table ap.protocols force row level security;
create policy ap_protocols_no_client on ap.protocols
  for all to anon, authenticated using (false) with check (false);

alter table ap.studies enable row level security;
alter table ap.studies force row level security;
create policy ap_studies_no_client on ap.studies
  for all to anon, authenticated using (false) with check (false);

alter table ap.results enable row level security;
alter table ap.results force row level security;
create policy ap_results_no_client on ap.results
  for all to anon, authenticated using (false) with check (false);

alter table ap.reports enable row level security;
alter table ap.reports force row level security;
create policy ap_reports_no_client on ap.reports
  for all to anon, authenticated using (false) with check (false);

alter table ap.renders enable row level security;
alter table ap.renders force row level security;
create policy ap_renders_no_client on ap.renders
  for all to anon, authenticated using (false) with check (false);

alter table ap.checks enable row level security;
alter table ap.checks force row level security;
create policy ap_checks_no_client on ap.checks
  for all to anon, authenticated using (false) with check (false);

alter table ap.deliveries enable row level security;
alter table ap.deliveries force row level security;
create policy ap_deliveries_no_client on ap.deliveries
  for all to anon, authenticated using (false) with check (false);

alter table ap.backlog enable row level security;
alter table ap.backlog force row level security;
create policy ap_backlog_no_client on ap.backlog
  for all to anon, authenticated using (false) with check (false);

alter table ap.links enable row level security;
alter table ap.links force row level security;
create policy ap_links_no_client on ap.links
  for all to anon, authenticated using (false) with check (false);
