"""Premières sources du module 2. Limites dans le registre, jamais en dur."""

from __future__ import annotations

from datetime import date

from asset_ia.governance import Governance

CHECKED = date(2026, 10, 30)

FIRST_SOURCES = (
    {
        "source_id": "crossref",
        "name": "Crossref",
        "provider_kind": "documents",
        "tier": 2,
        "access_method": "api",
        "base_url": "https://api.crossref.org",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-10-30 sur la documentation officielle Crossref ; polite pool via mailto ; pas de quota dans le code",
        "license_class": "libre",
        "terms_url": None,
        "terms_checked_on": CHECKED,
    },
    {
        "source_id": "openalex",
        "name": "OpenAlex",
        "provider_kind": "documents",
        "tier": 2,
        "access_method": "api",
        "base_url": "https://api.openalex.org",
        "auth_required": True,
        "key_ref": "OPENALEX_API_KEY",
        "rate_limit_note": "conditions lues le 2026-10-30 sur la documentation officielle OpenAlex ; clé gratuite obligatoire ; pas de quota dans le code",
        "license_class": "libre",
        "terms_url": None,
        "terms_checked_on": CHECKED,
    },
    {
        "source_id": "arxiv",
        "name": "arXiv",
        "provider_kind": "documents",
        "tier": 3,
        "access_method": "api",
        "base_url": "https://arxiv.org",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-10-30 sur la documentation officielle arXiv ; métadonnées CC0 ; texte selon la licence de chaque article ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": None,
        "terms_checked_on": CHECKED,
    },
)


def register_first_sources(governance: Governance) -> None:
    for item in FIRST_SOURCES:
        governance.register_source(actor="orchestrator", **item)


INSTITUTIONAL_CHECKED = date(2026, 11, 17)

INSTITUTIONAL_SOURCES = (
    {
        "source_id": "ecb",
        "name": "European Central Bank",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "rss",
        "base_url": "https://www.ecb.europa.eu/rss/wppub.html",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur la page copyright BCE ; reproduction WP/OP soumise a autorisation ; series SDMX hors Library ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": "https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "imf",
        "name": "International Monetary Fund",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "manuel",
        "base_url": "https://www.imf.org",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur la page copyright FMI ; pas de copie systematique ; series SDMX hors Library ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": "https://www.imf.org/en/about/copyright-and-terms",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "bis",
        "name": "Bank for International Settlements",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "rss",
        "base_url": "https://www.bis.org/doclist/wppubls.rss",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur les terms BRI ; extraits limites ; API stats hors Library ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": "https://www.bis.org/about/terms-conditions",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "oecd",
        "name": "Organisation for Economic Co-operation and Development",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "manuel",
        "base_url": "https://www.oecd.org",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur les terms OCDE ; CC BY 4.0 a partir du 1er juillet 2024 ; SDMX hors Library ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": "https://www.oecd.org/en/about/terms-conditions.html",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "worldbank",
        "name": "World Bank",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "api",
        "base_url": "https://search.worldbank.org/api/v3/wds",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur les terms Banque mondiale ; API Documents v3 non commerciale ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": "https://www.worldbank.org/ext/en/legal/terms-conditions",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "eurostat",
        "name": "Eurostat",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "manuel",
        "base_url": "https://ec.europa.eu/eurostat",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur la notice copyright Eurostat ; CC BY 4.0 pour les publications Eurostat ; API stats hors Library ; pas de quota dans le code",
        "license_class": "libre",
        "terms_url": "https://ec.europa.eu/eurostat/en/help/copyright-notice",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "insee",
        "name": "INSEE",
        "provider_kind": "documents",
        "tier": 1,
        "access_method": "manuel",
        "base_url": "https://www.insee.fr",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur la page Licence Ouverte INSEE ; series Melodi hors Library ; pas de quota dans le code",
        "license_class": "libre",
        "terms_url": "https://www.insee.fr/fr/information/2008466",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
)


def register_institutional_sources(governance: Governance) -> None:
    for item in INSTITUTIONAL_SOURCES:
        governance.register_source(actor="orchestrator", **item)


COMPANY_PRESS_SOURCES = (
    {
        "source_id": "edgar",
        "name": "SEC EDGAR",
        "provider_kind": "documents",
        "tier": 4,
        "access_method": "api",
        "base_url": "https://data.sec.gov",
        "auth_required": False,
        "key_ref": None,
        "rate_limit_note": "conditions lues le 2026-11-17 sur Developer Resources et Webmaster FAQ SEC ; User-Agent identifiant obligatoire ; debit Fair Access officiel lu ; pas de quota dans le code",
        "license_class": "public_protege",
        "terms_url": "https://www.sec.gov/about/developer-resources",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
    {
        "source_id": "marketaux",
        "name": "Marketaux",
        "provider_kind": "actualites",
        "tier": 5,
        "access_method": "api",
        "base_url": "https://api.marketaux.com",
        "auth_required": True,
        "key_ref": "MARKETAUX_API_KEY",
        "rate_limit_note": "conditions lues le 2026-11-17 sur marketaux.com/tos et la documentation API ; jeton obligatoire ; debit selon le plan, lu hors code ; pas de quota dans le code",
        "license_class": "restreint",
        "terms_url": "https://www.marketaux.com/tos",
        "terms_checked_on": INSTITUTIONAL_CHECKED,
    },
)


def register_company_press_sources(governance: Governance) -> None:
    for item in COMPANY_PRESS_SOURCES:
        governance.register_source(actor="orchestrator", **item)
