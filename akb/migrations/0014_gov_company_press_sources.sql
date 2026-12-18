-- Module 2 etape 13 : EDGAR T4 et presse T5. Pas de series XBRL. Pas de quota dans le code.
-- Metadonnees restreint autorisees (T-LB-09) ; texte integral toujours refuse (CK-LB-07).
-- Pas de donnees de joueurs.

do $m$
declare
  cname text;
begin
  select con.conname into cname
  from pg_constraint con
  join pg_class rel on rel.oid = con.conrelid
  join pg_namespace nsp on nsp.oid = rel.relnamespace
  where nsp.nspname = 'ar'
    and rel.relname = 'documents'
    and con.contype = 'c'
    and pg_get_constraintdef(con.oid) ilike '%license_class <>%restreint%';
  if cname is not null then
    execute format('alter table ar.documents drop constraint %I', cname);
  end if;
end
$m$;

insert into gov_sources (
  source_id, name, provider_kind, tier, access_method, base_url,
  auth_required, key_ref, rate_limit_note, license_class, terms_url, terms_checked_on
) values
  (
    'edgar', 'SEC EDGAR', 'documents', 4, 'api',
    'https://data.sec.gov',
    false, null,
    'conditions lues le 2026-11-17 sur Developer Resources et Webmaster FAQ SEC ; User-Agent identifiant obligatoire ; debit Fair Access officiel lu ; pas de quota dans le code',
    'public_protege',
    'https://www.sec.gov/about/developer-resources',
    date '2026-11-17'
  ),
  (
    'marketaux', 'Marketaux', 'actualites', 5, 'api',
    'https://api.marketaux.com',
    true, 'MARKETAUX_API_KEY',
    'conditions lues le 2026-11-17 sur marketaux.com/tos et la documentation API ; jeton obligatoire ; debit selon le plan, lu hors code ; pas de quota dans le code',
    'restreint',
    'https://www.marketaux.com/tos',
    date '2026-11-17'
  );
