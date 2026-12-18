-- Module 2 étape 8 : relations proposées et divergences. Pas de données de joueurs.

create table ar.relations (
  relation_id text primary key,
  from_id text not null,
  to_id text not null,
  relation text not null check (relation in (
    'uses','cites','confirms','partially_confirms','contradicts','not_comparable',
    'replicates','fails_to_replicate','updates','supersedes','derived_from')),
  note text,
  created_by text not null,
  human_validated boolean not null default false,
  created_at timestamptz not null default timezone('utc', now())
);

create table ar.divergences (
  divergence_id text primary key,
  question text not null,
  document_ids text[] not null,
  causes jsonb not null,
  status text not null default 'ouverte' check (status in (
    'ouverte','expliquee','non_resolue')),
  note text,
  created_at timestamptz not null default timezone('utc', now())
);

alter table ar.relations enable row level security;
alter table ar.relations force row level security;
create policy ar_relations_no_client on ar.relations
  for all to anon, authenticated using (false) with check (false);

alter table ar.divergences enable row level security;
alter table ar.divergences force row level security;
create policy ar_divergences_no_client on ar.divergences
  for all to anon, authenticated using (false) with check (false);
