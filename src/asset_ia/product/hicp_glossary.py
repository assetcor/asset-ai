"""Glossaire BCE. Métadonnées lues sur la page. Le texte n'est pas stocké."""

from __future__ import annotations

import re
from datetime import date

from asset_ia.akb.library.store import TEXT_OK
from asset_ia.errors import INSUFFICIENT_DATA, OUT_OF_DOMAIN, AssetError

_PUBLISHED = re.compile(
    r'property="article:published_time"\s+content="(\d{4}-\d{2}-\d{2})"'
)
_TITLE = re.compile(r'property="og:title" content="([^"]+)"')
_LANG = re.compile(r'<html[^>]*\blang="([A-Za-z-]+)"')
_URL = re.compile(r'rel="canonical" href="(https://[^"]+)"')
_AUTHOR = re.compile(r'<meta name="author" content="([^"]+)"')


def published_on(html: str) -> date:
    found = _PUBLISHED.search(html or "")
    if found is None:
        raise AssetError(INSUFFICIENT_DATA, "article:published_time absent")
    return date.fromisoformat(found.group(1))


def register_glossary(library, html: str) -> dict:
    source = library.governance.get_source("ecb")
    if source["license_class"] in TEXT_OK:
        raise AssetError(OUT_OF_DOMAIN, "licence BCE inattendue pour un texte non stocké")
    title = _required(_TITLE, html, "og:title absent")
    language = _required(_LANG, html, "langue de la page absente")
    url = _required(_URL, html, "url canonique absente")
    author = _required(_AUTHOR, html, "auteur absent")
    day = published_on(html)
    stored = library.create_document(
        actor="source_adapter",
        source_id="ecb",
        title=title,
        language=language,
        published_on=day,
        version_published_on=day,
        license_class=source["license_class"],
        doc_type="document_officiel",
        access_conditions=source["rate_limit_note"],
        external_ids={"url": url},
        authors=[author],
        organization=author,
    )
    if stored["text_stored"]:
        raise AssetError(OUT_OF_DOMAIN, "texte du glossaire BCE stocké")
    return stored


def _required(pattern: re.Pattern, html: str, message: str) -> str:
    found = pattern.search(html or "")
    if found is None or not found.group(1).strip():
        raise AssetError(INSUFFICIENT_DATA, message)
    return found.group(1).strip()
