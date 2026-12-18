-- Index SQL des résultats (JSON source). Pas d'embeddings. Chiffres par filtres.

create view ap.result_index as
select
  r.report_id,
  r.kind,
  r.status,
  r.snapshot_id,
  (r.body #>> '{snapshot,taken_at}')::timestamptz as taken_at,
  (timezone('Europe/Paris', (r.body #>> '{snapshot,taken_at}')::timestamptz))::date as copy_date_paris,
  coalesce((r.body #>> '{snapshot,simulated}')::boolean, false) as simulated,
  item->>'key' as result_key,
  item->>'level' as level,
  item->>'unit' as unit,
  (item->>'n')::int as n,
  item->'value' as value,
  item->>'statement' as statement,
  item->>'reason' as reason,
  item->>'allowed_reading' as allowed_reading,
  item->>'forbidden_reading' as forbidden_reading
from ap.reports r
cross join lateral jsonb_array_elements(coalesce(r.body->'results', '[]'::jsonb)) as item;

alter view ap.result_index set (security_invoker = true);

revoke all on ap.result_index from public;
revoke all on ap.result_index from anon;
revoke all on ap.result_index from authenticated;
grant select on ap.result_index to service_role;
