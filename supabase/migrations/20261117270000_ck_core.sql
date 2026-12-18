-- Module 3 etape S5.1 : fiches Core Knowledge. 13 types dans le schema.
-- Vague 1 en service : definition, methode, formule, limite, parametre_date, regle_operationnelle.
-- Pas de colonne vectorielle (V-LB-02). Texte canonique FR ; cles EN (ADR-0007).
-- Colonne reviewer des maintenant (ADR-0005). Pas de donnees de joueurs.

create table ck_items (
  item_id text primary key,
  canonical_key text not null unique,
  item_type text not null check (item_type in (
    'definition','relation_theorique','methode','formule','limite',
    'resultat_empirique','synthese','parametre_date','regle_operationnelle',
    'composant','sectoriel','comportemental_asset_play','hypothese')),
  nature text not null check (nature in (
    'observation','hypothese','resultat','connaissance_reutilisable')),
  domain text[] not null default '{}',
  status text not null default 'candidate' check (status in (
    'candidate','under_review','validated','contested','deprecated','rejected')),
  current_version_id text,
  created_at timestamptz not null default timezone('utc', now())
);

create table ck_item_versions (
  version_id text primary key,
  item_id text not null references ck_items(item_id),
  version_label text not null,
  title_fr text not null,
  title_en text not null,
  title_en_is_translation boolean not null default true,
  translation_stale boolean not null default false,
  statement text not null,
  explanation text,
  application_context text,
  conditions_of_relevance text,
  scope jsonb not null default '{}'::jsonb,
  type_payload jsonb not null default '{}'::jsonb,
  limits text,
  uncertainties text,
  evidence_grade smallint check (evidence_grade between 1 and 4),
  validation_level text not null check (validation_level in (
    'leger','standard','fort','critique')),
  valid_from date,
  expires_on date,
  last_verified_on date,
  change_reason text,
  created_by text not null,
  created_at timestamptz not null default timezone('utc', now()),
  unique (item_id, version_label)
);

create table ck_evidence (
  evidence_id text primary key,
  version_id text not null references ck_item_versions(version_id),
  evidence_kind text not null check (evidence_kind in (
    'document','passage','etude_interne','methode_aqe',
    'rapport_asset_play','jeu_de_donnees')),
  target_id text not null,
  target_version text,
  role text not null check (role in (
    'soutient','contredit','contexte','definition','calcul')),
  independence_group text,
  note text
);

create table ck_reviews (
  review_id text primary key,
  version_id text not null references ck_item_versions(version_id),
  proposer text not null,
  reviewer text not null,
  decision text check (decision in (
    'valider','rejeter','complements','contester','deprecier')),
  checklist jsonb not null,
  dissent text,
  decided_at timestamptz,
  constraint reviewer_not_proposer check (reviewer <> proposer)
);

create table ck_relations (
  relation_id text primary key,
  from_item text not null references ck_items(item_id),
  to_item text not null references ck_items(item_id),
  relation text not null check (relation in (
    'defines','depends_on','uses','specializes','part_of','alternative_to',
    'supports','contradicts','supersedes','derived_from','implemented_by')),
  note text
);

create table ck_aliases (
  alias text not null,
  language text not null,
  kind text not null default 'canonique' check (kind in ('canonique','traduction')),
  item_id text not null references ck_items(item_id),
  primary key (alias, language, item_id)
);

create table ck_revalidation_queue (
  queue_id text primary key,
  item_id text not null references ck_items(item_id),
  trigger text not null,
  raised_at timestamptz not null default timezone('utc', now()),
  priority smallint not null default 3,
  status text not null default 'ouverte'
);

alter table ck_items enable row level security;
alter table ck_items force row level security;
create policy ck_items_no_client on ck_items
  for all to anon, authenticated using (false) with check (false);

alter table ck_item_versions enable row level security;
alter table ck_item_versions force row level security;
create policy ck_item_versions_no_client on ck_item_versions
  for all to anon, authenticated using (false) with check (false);

alter table ck_evidence enable row level security;
alter table ck_evidence force row level security;
create policy ck_evidence_no_client on ck_evidence
  for all to anon, authenticated using (false) with check (false);

alter table ck_reviews enable row level security;
alter table ck_reviews force row level security;
create policy ck_reviews_no_client on ck_reviews
  for all to anon, authenticated using (false) with check (false);

alter table ck_relations enable row level security;
alter table ck_relations force row level security;
create policy ck_relations_no_client on ck_relations
  for all to anon, authenticated using (false) with check (false);

alter table ck_aliases enable row level security;
alter table ck_aliases force row level security;
create policy ck_aliases_no_client on ck_aliases
  for all to anon, authenticated using (false) with check (false);

alter table ck_revalidation_queue enable row level security;
alter table ck_revalidation_queue force row level security;
create policy ck_revalidation_queue_no_client on ck_revalidation_queue
  for all to anon, authenticated using (false) with check (false);
