-- Catalogue à collecter et captures datées. Statut du backlog modifiable.
-- Les captures sont immuables. Pas de données de joueurs. Pas de reconstitution.

insert into ap.backlog (backlog_id, item, needed_for, status) values
  ('cours_avant_decision', 'Cours avant chaque décision ; historique avant juillet', 'reactions,signal_bitcoin', 'ouvert'),
  ('cours_positions_ouvertes', 'Cours des positions non vendues', 'gains_realisables', 'ouvert'),
  ('lignes_cash_par_decision', 'Lignes et cash par décision, pas seulement l''instantané', 'risque', 'ouvert'),
  ('rang_date', 'Rang daté (vintage)', 'rang', 'ouvert'),
  ('recompenses', 'Récompenses datées', 'evenements_jeu', 'ouvert'),
  ('defis', 'Défis datés', 'evenements_jeu', 'ouvert'),
  ('effectif_30_sujets', 'Effectif d''au moins 30 sujets pour une médiane collective', 'medianes_collectives', 'ouvert'),
  ('cadence_hebdomadaire', 'Deux rapports publiés à une semaine d''intervalle', 'deplacement_hebdo', 'ouvert');

create table ap.captures (
  capture_id text primary key,
  backlog_id text not null references ap.backlog(backlog_id),
  observed_at timestamptz not null,
  recorded_at timestamptz not null default timezone('utc', now()),
  source text not null,
  payload jsonb not null,
  hash text not null unique
);

create trigger ap_captures_append_only
  before insert or update or delete on ap.captures
  for each row execute procedure ap_append_only();

alter table ap.captures enable row level security;
alter table ap.captures force row level security;
create policy ap_captures_no_client on ap.captures
  for all to anon, authenticated using (false) with check (false);
