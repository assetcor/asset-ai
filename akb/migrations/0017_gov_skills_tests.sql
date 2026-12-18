-- S7.7 : liste des tests de comportement sur gov_skills (M4 9.3).

alter table gov_skills
  add column if not exists tests text[] not null default '{}';
