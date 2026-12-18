"""Adaptateurs de métadonnées. Pas d'appel HTTP ; le transport est injecté."""

from asset_ia.akb.library.adapters.arxiv import parse_arxiv
from asset_ia.akb.library.adapters.crossref import parse_crossref
from asset_ia.akb.library.adapters.edgar import parse_edgar
from asset_ia.akb.library.adapters.marketaux import parse_marketaux
from asset_ia.akb.library.adapters.openalex import parse_openalex
from asset_ia.akb.library.adapters.rss import (
    parse_bis,
    parse_ecb,
    parse_eurostat,
    parse_imf,
    parse_insee,
    parse_oecd,
)
from asset_ia.akb.library.adapters.worldbank import parse_worldbank

PARSERS = {
    "crossref": parse_crossref,
    "openalex": parse_openalex,
    "arxiv": parse_arxiv,
    "ecb": parse_ecb,
    "imf": parse_imf,
    "bis": parse_bis,
    "oecd": parse_oecd,
    "worldbank": parse_worldbank,
    "eurostat": parse_eurostat,
    "insee": parse_insee,
    "edgar": parse_edgar,
    "marketaux": parse_marketaux,
}

__all__ = [
    "PARSERS",
    "parse_arxiv",
    "parse_bis",
    "parse_crossref",
    "parse_edgar",
    "parse_ecb",
    "parse_eurostat",
    "parse_imf",
    "parse_insee",
    "parse_marketaux",
    "parse_oecd",
    "parse_openalex",
    "parse_worldbank",
]
