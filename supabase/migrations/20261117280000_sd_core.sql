-- Source Data. Guide 5.9 et 6.5. Séries hors AKB. Instantanés rejouables.
-- ADR-0013 (durée de conservation) non tranché : pas de purge dans cette migration.

create schema if not exists sd;

create table sd.datasets (
  dataset_id text primary key,
  source_id text not null,
  series_ref text not null,
  frequency text,
  unit text not null,
  currency text
);

create table sd.snapshots (
  snapshot_id text primary key,
  dataset_id text not null references sd.datasets(dataset_id),
  as_of timestamptz not null,
  retrieved_at timestamptz not null default timezone('utc', now()),
  content_hash text not null,
  storage_path text,
  quality jsonb
);

alter table sd.datasets enable row level security;
alter table sd.datasets force row level security;
create policy sd_datasets_no_client on sd.datasets
  for all to anon, authenticated using (false) with check (false);

alter table sd.snapshots enable row level security;
alter table sd.snapshots force row level security;
create policy sd_snapshots_no_client on sd.snapshots
  for all to anon, authenticated using (false) with check (false);
