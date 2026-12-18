-- Module 2 étape 7 : études internes. Pas de données de joueurs.

create table ar.internal_studies (
  study_id text primary key,
  version_label text not null,
  question text not null,
  objective text,
  period_start date,
  period_end date,
  producer text not null,
  sources_used jsonb not null default '[]'::jsonb,
  methods jsonb not null default '[]'::jsonb,
  aqe_envelopes jsonb,
  results jsonb,
  limits text,
  uncertainties jsonb,
  evidence jsonb not null,
  validation_status text not null default 'en_cours' check (validation_status in (
    'en_cours','terminee','en_attente_validation','revisee','validee','contestee','obsolete')),
  supersedes text,
  created_at timestamptz not null default timezone('utc', now())
);

alter table ar.internal_studies enable row level security;
alter table ar.internal_studies force row level security;
create policy ar_internal_studies_no_client on ar.internal_studies
  for all to anon, authenticated using (false) with check (false);
