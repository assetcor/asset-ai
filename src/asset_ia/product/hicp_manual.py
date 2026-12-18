"""Page produit du manuel IPCH. La date, le titre, la langue et le doi sont lus, pas déduits."""

from __future__ import annotations

import re
from datetime import date

from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.errors import INSUFFICIENT_DATA, AssetError

_RELEASE = re.compile(
    r'property="og:book:release_date" content="(\d{4}-\d{2}-\d{2})T'
)
_TITLE = re.compile(r'property="og:title" content="([^"]+)"')
_LANG = re.compile(r"<html[^>]*\blang=\"([A-Za-z-]+)\"")
_DOI = re.compile(r"<span>doi:</span>\s*([0-9.]+/[0-9.]+)")
_AUTHOR = re.compile(r'property="og:book:author" content="([^"]+)"')


def release_date(html: str) -> date:
    found = _RELEASE.search(html or "")
    if found is None:
        raise AssetError(INSUFFICIENT_DATA, "og:book:release_date absent")
    return date.fromisoformat(found.group(1))


def product_title(html: str) -> str:
    found = _TITLE.search(html or "")
    if found is None or not found.group(1).strip():
        raise AssetError(INSUFFICIENT_DATA, "og:title absent")
    return found.group(1)


def product_language(html: str) -> str:
    found = _LANG.search(html or "")
    if found is None:
        raise AssetError(INSUFFICIENT_DATA, "langue de la page absente")
    return found.group(1)


def product_author(html: str) -> str:
    found = _AUTHOR.search(html or "")
    if found is None or not found.group(1).strip():
        raise AssetError(INSUFFICIENT_DATA, "og:book:author absent")
    return found.group(1).strip()


def product_doi(html: str) -> str:
    found = _DOI.search(html or "")
    if found is None:
        raise AssetError(INSUFFICIENT_DATA, "doi absent")
    return found.group(1)


def ingest_manual(library, pdf_bytes: bytes, product_html: str) -> dict:
    published = release_date(product_html)
    stored = ingest_native_pdf(
        library,
        pdf_bytes,
        actor="source_adapter",
        source_id="eurostat",
        title=product_title(product_html),
        language=product_language(product_html),
        published_on=published,
        version_published_on=published,
        license_class="libre",
        doc_type="rapport_institutionnel",
        external_ids={"doi": product_doi(product_html)},
        authors=[product_author(product_html)],
        organization=product_author(product_html),
    )
    if stored["published_on"] != published.isoformat() or not stored["text_stored"]:
        raise AssetError(INSUFFICIENT_DATA, "manuel non stocké")
    return stored


ANNUAL_CONTRIBUTION_EXCERPT = (
    "8.6.3 Contributions to the annual rate In general, the concept of contributions "
    "per se is no longer well defined in chained indices anddifferent approaches produce "
    "different results with different properties. Here, two competing approaches are "
    "presented: one that assures additivity (Ribe contributions) and one that has a "
    "direct interpretation (Kirchner contributions)"
)


def add_annual_contribution_passage(library, version_id: str) -> dict:
    version = library.versions.get(version_id)
    if version is None or not version.get("text"):
        raise AssetError(INSUFFICIENT_DATA, "texte du manuel absent")
    folded = " ".join(version["text"].split())
    excerpt = " ".join(ANNUAL_CONTRIBUTION_EXCERPT.split())
    if excerpt not in folded or "page 279" not in folded:
        raise AssetError(INSUFFICIENT_DATA, "passage 8.6.3 page 279 absent du texte stocké")
    return library.add_passage(
        version_id,
        actor="source_adapter",
        text=excerpt,
        section_path="8.6.3",
        page_from=279,
        page_to=279,
        position=1,
        is_excerpt=True,
    )
