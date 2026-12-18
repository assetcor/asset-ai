-- Module 2 étape 4 : passages et tableaux. Pas de colonne vectorielle (V-LB-02).
-- Un passage exige une section ou une page (CK-LB-08).

create table ar.passages (
  passage_id text primary key,
  version_id text not null references ar.document_versions(version_id),
  section_path text,
  position int not null,
  page_from int,
  page_to int,
  text text not null,
  is_excerpt boolean not null default false,
  language text,
  unique (version_id, position),
  check (section_path is not null or page_from is not null)
);

create table ar.extracted_tables (
  table_id text primary key,
  version_id text not null references ar.document_versions(version_id),
  caption text,
  page int,
  columns jsonb not null,
  rows jsonb not null,
  units jsonb not null,
  extraction_method text,
  extraction_confidence numeric,
  verified boolean not null default false
);

alter table ar.passages enable row level security;
alter table ar.passages force row level security;
create policy ar_passages_no_client on ar.passages
  for all to anon, authenticated using (false) with check (false);

alter table ar.extracted_tables enable row level security;
alter table ar.extracted_tables force row level security;
create policy ar_extracted_tables_no_client on ar.extracted_tables
  for all to anon, authenticated using (false) with check (false);
