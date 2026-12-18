-- Registre des méthodes AQE. Guide, partie 6.5.
-- Les fiches Core Knowledge (ck_key) seront liées plus tard, module 3.

create schema if not exists aqe;

create table aqe.methods (
  method_id text not null,
  method_version text not null,
  family text not null,
  ck_key text,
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
  test_id text not null,
  blocking boolean not null default true,
  failure_code text not null check (failure_code in (
    'INPUT_INVALID','PRECONDITION_FAILED','INSUFFICIENT_DATA',
    'NON_CONVERGENCE','OUT_OF_DOMAIN','AMBIGUOUS_INPUT')),
  description text not null
);

alter table aqe.methods enable row level security;
alter table aqe.methods force row level security;
create policy aqe_methods_no_client on aqe.methods
  for all to anon, authenticated using (false) with check (false);

alter table aqe.preconditions enable row level security;
alter table aqe.preconditions force row level security;
create policy aqe_preconditions_no_client on aqe.preconditions
  for all to anon, authenticated using (false) with check (false);
