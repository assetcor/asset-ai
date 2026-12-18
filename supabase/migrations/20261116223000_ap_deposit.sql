-- Dépôt distant des rapports Asset Play. Création seule. Pas de données de joueurs.

create extension if not exists pgcrypto with schema extensions;

create table ap.intake (
  intake_id text primary key,
  received_at timestamptz not null default timezone('utc', now()),
  kind text not null check (kind in ('essai','publie')),
  source text not null check (source in ('analytics_go','sunday_send')),
  payload jsonb not null,
  render_format text check (render_format in ('html','texte','json')),
  render_content text,
  hash text not null unique
);

create trigger ap_intake_append_only
  before insert or update or delete on ap.intake
  for each row execute procedure ap_append_only();

alter table ap.intake enable row level security;
alter table ap.intake force row level security;
create policy ap_intake_no_client on ap.intake
  for all to anon, authenticated using (false) with check (false);

create function public.ap_deposit_report(
  p_report jsonb,
  p_render_format text,
  p_render_content text,
  p_source text
)
returns jsonb
language plpgsql
security definer
set search_path = ap, public
as $$
declare
  v_hash text;
  v_report_id text;
  v_snapshot jsonb;
  v_existing text;
begin
  if p_report is null or p_report->>'report_id' is null or p_report->>'hash' is null then
    raise exception 'PRECONDITION_FAILED rapport incomplet';
  end if;
  if coalesce(p_report #>> '{snapshot,simulated}', '') <> 'true' then
    raise exception 'PRECONDITION_FAILED drapeau simulé absent';
  end if;
  if p_source not in ('analytics_go','sunday_send') then
    raise exception 'INPUT_INVALID source inconnue';
  end if;
  v_hash := p_report->>'hash';
  v_report_id := p_report->>'report_id';
  v_snapshot := p_report->'snapshot';

  select report_id into v_existing from ap.reports where hash = v_hash;
  if v_existing is not null then
    return jsonb_build_object('report_id', v_existing, 'hash', v_hash, 'idempotent', true);
  end if;

  if exists (select 1 from ap.reports where report_id = v_report_id) then
    raise exception 'OUT_OF_DOMAIN rapport publié immuable : déposer une nouvelle version';
  end if;

  insert into ap.snapshots (
    snapshot_id, taken_at, period_start, period_end, counts, excluded, hash
  ) values (
    v_snapshot->>'snapshot_id',
    (v_snapshot->>'taken_at')::timestamptz,
    nullif(v_snapshot->>'period_start', '')::date,
    nullif(v_snapshot->>'period_end', '')::date,
    jsonb_build_object(
      'trades', (v_snapshot->>'trades')::int,
      'subjects', (v_snapshot->>'subjects')::int,
      'portfolios', (v_snapshot->>'portfolios')::int,
      'capital_bench_subjects', (v_snapshot->>'capital_bench_subjects')::int,
      'simulated', true
    ),
    jsonb_build_object(
      'fees_excluded', (v_snapshot->>'fees_excluded')::int,
      'after_cutoff_excluded', (v_snapshot->>'after_cutoff_excluded')::int
    ),
    v_hash
  )
  on conflict (snapshot_id) do nothing;

  insert into ap.protocols (protocol_id, parameters, valid_from)
  values (
    coalesce(p_report->>'protocol_id', 'aai-v3-windows-1'),
    coalesce(p_report->'protocol', '{}'::jsonb),
    timezone('utc', now())
  )
  on conflict (protocol_id) do nothing;

  insert into ap.reports (
    report_id, type, version_label, structure_version, kind, status,
    snapshot_id, protocol_id, language, body, created_at, sent_at, hash
  ) values (
    v_report_id,
    p_report->>'type',
    p_report->>'version_label',
    p_report->>'structure_version',
    p_report->>'kind',
    p_report->>'status',
    v_snapshot->>'snapshot_id',
    coalesce(p_report->>'protocol_id', 'aai-v3-windows-1'),
    p_report->>'language',
    p_report,
    coalesce((p_report->>'created_at')::timestamptz, timezone('utc', now())),
    nullif(p_report->>'sent_at', '')::timestamptz,
    v_hash
  );

  insert into ap.intake (
    intake_id, kind, source, payload, render_format, render_content, hash
  ) values (
    'in-' || v_report_id,
    p_report->>'kind',
    p_source,
    p_report,
    nullif(p_render_format, ''),
    p_render_content,
    v_hash
  )
  on conflict (hash) do nothing;

  if p_render_content is not null then
    insert into ap.renders (render_id, report_id, format, content, hash)
    values (
      v_report_id || '-' || coalesce(nullif(p_render_format, ''), 'texte'),
      v_report_id,
      coalesce(nullif(p_render_format, ''), 'texte'),
      p_render_content,
      v_hash
    );
  end if;

  if p_report->>'sent_at' is not null then
    insert into ap.deliveries (
      delivery_id, report_id, channel, sent_at, status
    ) values (
      'dl-' || v_report_id,
      v_report_id,
      'email',
      (p_report->>'sent_at')::timestamptz,
      'sent'
    );
  end if;

  return jsonb_build_object('report_id', v_report_id, 'hash', v_hash, 'idempotent', false);
end;
$$;

revoke all on function public.ap_deposit_report(jsonb, text, text, text) from public;
revoke all on function public.ap_deposit_report(jsonb, text, text, text) from anon;
revoke all on function public.ap_deposit_report(jsonb, text, text, text) from authenticated;
grant execute on function public.ap_deposit_report(jsonb, text, text, text) to service_role;

create function public.ap_deposit_intake(
  p_payload jsonb,
  p_kind text,
  p_source text,
  p_render_format text,
  p_render_content text
)
returns jsonb
language plpgsql
security definer
set search_path = ap, public
as $$
declare
  v_hash text;
  v_id text;
begin
  if p_payload is null then
    raise exception 'PRECONDITION_FAILED payload absent';
  end if;
  if p_kind not in ('essai','publie') or p_source not in ('analytics_go','sunday_send') then
    raise exception 'INPUT_INVALID kind ou source';
  end if;
  if p_payload::text ~* 'subject_id|profile_id|subject_map' then
    raise exception 'INPUT_INVALID données de joueurs refusées';
  end if;
  v_hash := encode(extensions.digest(convert_to(p_payload::text, 'UTF8'), 'sha256'), 'hex');
  select intake_id into v_id from ap.intake where hash = v_hash;
  if v_id is not null then
    return jsonb_build_object('intake_id', v_id, 'hash', v_hash, 'idempotent', true);
  end if;
  v_id := 'in-' || substr(v_hash, 1, 24);
  insert into ap.intake (
    intake_id, kind, source, payload, render_format, render_content, hash
  ) values (
    v_id, p_kind, p_source, p_payload, nullif(p_render_format, ''), p_render_content, v_hash
  );
  return jsonb_build_object('intake_id', v_id, 'hash', v_hash, 'idempotent', false);
end;
$$;

revoke all on function public.ap_deposit_intake(jsonb, text, text, text, text) from public;
revoke all on function public.ap_deposit_intake(jsonb, text, text, text, text) from anon;
revoke all on function public.ap_deposit_intake(jsonb, text, text, text, text) from authenticated;
grant execute on function public.ap_deposit_intake(jsonb, text, text, text, text) to service_role;
