-- Module 2 etape 12 : sources institutionnelles T1 (publications, pas les series).
-- Series SDMX / Melodi / stats API restent Source Data. Pas de quota dans le code.
-- Pas de Banque de France (V-LB-04 non relue pour cette source). Pas de donnees de joueurs.

insert into gov_sources (
  source_id, name, provider_kind, tier, access_method, base_url,
  auth_required, key_ref, rate_limit_note, license_class, terms_url, terms_checked_on
) values
  (
    'ecb', 'European Central Bank', 'documents', 1, 'rss',
    'https://www.ecb.europa.eu/rss/wppub.html',
    false, null,
    'conditions lues le 2026-11-17 sur la page copyright BCE ; reproduction WP/OP soumise a autorisation ; series SDMX hors Library ; pas de quota dans le code',
    'public_protege',
    'https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html',
    date '2026-11-17'
  ),
  (
    'imf', 'International Monetary Fund', 'documents', 1, 'manuel',
    'https://www.imf.org',
    false, null,
    'conditions lues le 2026-11-17 sur la page copyright FMI ; pas de copie systematique ; series SDMX hors Library ; pas de quota dans le code',
    'public_protege',
    'https://www.imf.org/en/about/copyright-and-terms',
    date '2026-11-17'
  ),
  (
    'bis', 'Bank for International Settlements', 'documents', 1, 'rss',
    'https://www.bis.org/doclist/wppubls.rss',
    false, null,
    'conditions lues le 2026-11-17 sur les terms BRI ; extraits limites ; API stats hors Library ; pas de quota dans le code',
    'public_protege',
    'https://www.bis.org/about/terms-conditions',
    date '2026-11-17'
  ),
  (
    'oecd', 'Organisation for Economic Co-operation and Development', 'documents', 1, 'manuel',
    'https://www.oecd.org',
    false, null,
    'conditions lues le 2026-11-17 sur les terms OCDE ; CC BY 4.0 a partir du 1er juillet 2024 ; SDMX hors Library ; pas de quota dans le code',
    'public_protege',
    'https://www.oecd.org/en/about/terms-conditions.html',
    date '2026-11-17'
  ),
  (
    'worldbank', 'World Bank', 'documents', 1, 'api',
    'https://search.worldbank.org/api/v3/wds',
    false, null,
    'conditions lues le 2026-11-17 sur les terms Banque mondiale ; API Documents v3 non commerciale ; pas de quota dans le code',
    'public_protege',
    'https://www.worldbank.org/ext/en/legal/terms-conditions',
    date '2026-11-17'
  ),
  (
    'eurostat', 'Eurostat', 'documents', 1, 'manuel',
    'https://ec.europa.eu/eurostat',
    false, null,
    'conditions lues le 2026-11-17 sur la notice copyright Eurostat ; CC BY 4.0 pour les publications Eurostat ; API stats hors Library ; pas de quota dans le code',
    'libre',
    'https://ec.europa.eu/eurostat/en/help/copyright-notice',
    date '2026-11-17'
  ),
  (
    'insee', 'INSEE', 'documents', 1, 'manuel',
    'https://www.insee.fr',
    false, null,
    'conditions lues le 2026-11-17 sur la page Licence Ouverte INSEE ; series Melodi hors Library ; pas de quota dans le code',
    'libre',
    'https://www.insee.fr/fr/information/2008466',
    date '2026-11-17'
  );
