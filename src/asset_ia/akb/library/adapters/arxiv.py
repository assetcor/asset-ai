"""Parseur arXiv Atom (export.arxiv.org/api/query). Manuel officiel, section 3.3.2."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, List, Optional
from xml.etree import ElementTree as ET

from asset_ia.akb.library.identifiers import (
    add_id,
    arxiv_version_label,
    normalize_arxiv,
    normalize_doi,
)
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_NS = "{http://arxiv.org/schemas/atom}"


def parse_arxiv(payload: Any) -> dict:
    if not isinstance(payload, str) or not payload.strip():
        raise AssetError(INPUT_INVALID, "réponse arXiv invalide")
    try:
        root = ET.fromstring(payload)
    except ET.ParseError as exc:
        raise AssetError(INPUT_INVALID, "Atom arXiv illisible") from exc
    entries = root.findall(f"{ATOM}entry")
    if not entries:
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non résolu auprès d'arXiv",
        )
    if len(entries) != 1:
        raise AssetError(INPUT_INVALID, "réponse arXiv : un seul entry attendu")
    entry = entries[0]
    title = _child_text(entry, f"{ATOM}title")
    if title.lower().startswith("error"):
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non résolu auprès d'arXiv",
        )
    entry_id = _child_text(entry, f"{ATOM}id")
    published = _atom_date(_child_text(entry, f"{ATOM}published"), "published")
    updated_raw = entry.findtext(f"{ATOM}updated")
    version_date = (
        _atom_date(updated_raw.strip(), "updated") if updated_raw and updated_raw.strip() else published
    )
    authors = _authors(entry)
    external_ids = {}
    add_id(external_ids, "arxiv", normalize_arxiv(entry_id))
    doi_el = entry.find(f"{ARXIV_NS}doi")
    if doi_el is not None and doi_el.text and doi_el.text.strip():
        add_id(external_ids, "doi", normalize_doi(doi_el.text))
    else:
        doi_link = _doi_link(entry)
        if doi_link:
            add_id(external_ids, "doi", normalize_doi(doi_link))
    abstract = entry.findtext(f"{ATOM}summary")
    abstract = " ".join(abstract.split()) if abstract and abstract.strip() else None
    return {
        "source_id": "arxiv",
        "title": " ".join(title.split()),
        "language": "autre",
        "published_on": published,
        "version_published_on": version_date,
        "license_class": "public_protege",
        "access_conditions": "métadonnées CC0 ; texte non stocké (licence article absente de l'API de requête)",
        "doc_type": "preprint",
        "peer_reviewed": False,
        "external_ids": external_ids,
        "authors": authors,
        "organization": None,
        "abstract": abstract,
        "version_label": arxiv_version_label(entry_id),
    }


def _child_text(entry: ET.Element, tag: str) -> str:
    text = entry.findtext(tag)
    if not text or not text.strip():
        raise AssetError(INPUT_INVALID, f"champ Atom {tag} absent")
    return text.strip()


def _atom_date(value: str, label: str) -> date:
    stamp = value.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(stamp).date()
    except ValueError as exc:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} illisible") from exc


def _authors(entry: ET.Element) -> List[str]:
    names: List[str] = []
    for author in entry.findall(f"{ATOM}author"):
        name = author.findtext(f"{ATOM}name")
        if name and name.strip():
            names.append(name.strip())
    if not names:
        raise AssetError(INPUT_INVALID, "auteurs arXiv absents")
    return names


def _doi_link(entry: ET.Element) -> Optional[str]:
    for link in entry.findall(f"{ATOM}link"):
        if link.get("title") == "doi" and link.get("href"):
            return link.get("href")
    return None
