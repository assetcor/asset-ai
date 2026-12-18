-- S8.2 : une observation d'échéance n'est ni mise à jour ni supprimée.

create function gov_insert_only()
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

create trigger gov_forecast_outcomes_append_only
  before insert or update or delete on gov_forecast_outcomes
  for each row execute procedure gov_insert_only();
