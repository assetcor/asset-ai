-- Module 2 : documents et versions. Le registre des sources reste gov_sources (ADR-0006).
-- Pas de colonne vectorielle : dimension d'embedding non confirmée (V-LB-02, V-LB-03).
-- Pas de données de joueurs. Pas de quota d'API en dur.

insert into gov_sources (
  source_id, name, provider_kind, tier, access_method, base_url,
  auth_required, key_ref, rate_limit_note, license_class, terms_url, terms_checked_on
) values
  (
    'crossref', 'Crossref', 'documents', 2, 'api', 'https://api.crossref.org',
    false, null,
    'conditions lues le 2026-10-30 sur la documentation officielle Crossref ; polite pool via mailto ; pas de quota dans le code',
    'libre', null, date '2026-10-30'
  ),
  (
    'openalex', 'OpenAlex', 'documents', 2, 'api', 'https://api.openalex.org',
    true, 'OPENALEX_API_KEY',
    'conditions lues le 2026-10-30 sur la documentation officielle OpenAlex ; clé gratuite obligatoire ; pas de quota dans le code',
    'libre', null, date '2026-10-30'
  ),
  (
    'arxiv', 'arXiv', 'documents', 3, 'api', 'https://arxiv.org',
    false, null,
    'conditions lues le 2026-10-30 sur la documentation officielle arXiv ; métadonnées CC0 ; texte selon la licence de chaque article ; pas de quota dans le code',
    'public_protege', null, date '2026-10-30'
  );

create schema if not exists ar;

create table ar.documents (
  document_id text primary key,
  source_id text not null references gov_sources(source_id),
  doc_type text not null,
  peer_reviewed boolean,
  title text not null,
  authors jsonb,
  organization text,
  language text not null,
  published_on date,
  collected_on timestamptz not null default timezone('utc', now()),
  external_ids jsonb not null default '{}'::jsonb,
  canonical_url text,
  domain_tags text[],
  abstract text,
  license_class text not null check (license_class in (
    'libre','public_protege','restreint','interne')),
  access_conditions text,
  verification_status text not null default 'importe_non_verifie',
  retraction_status text not null default 'aucune_alerte',
  current_version_id text,
  created_at timestamptz not null default timezone('utc', now()),
  check (license_class <> 'restreint')
);

create table ar.document_versions (
  version_id text primary key,
  document_id text not null references ar.documents(document_id),
  version_label text not null,
  published_on date,
  collected_on timestamptz not null default timezone('utc', now()),
  content_hash text,
  text_stored boolean not null default false,
  storage_path text,
  extraction_method text,
  extraction_confidence numeric,
  unique (document_id, version_label),
  check (text_stored = false or storage_path is not null)
);

alter table ar.documents enable row level security;
alter table ar.documents force row level security;
create policy ar_documents_no_client on ar.documents
  for all to anon, authenticated using (false) with check (false);

alter table ar.document_versions enable row level security;
alter table ar.document_versions force row level security;
create policy ar_document_versions_no_client on ar.document_versions
  for all to anon, authenticated using (false) with check (false);
