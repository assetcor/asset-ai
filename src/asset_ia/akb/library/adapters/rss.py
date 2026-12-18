"""Parseur RSS 2.0 / Atom pour publications institutionnelles. Pas d'appel reseau."""

from __future__ import annotations

from datetime import date, datetime
from email.utils import parsedate_to_datetime
from typing import Any, Dict, List, Optional
from xml.etree import ElementTree as ET

from asset_ia.akb.library.identifiers import add_id, canonical_url
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

ATOM = "{http://www.w3.org/2005/Atom}"
OECD_CC_BY_START = date(2024, 7, 1)

PROFILES: Dict[str, dict] = {
    "ecb": {
        "organization": "European Central Bank",
        "license_class": "public_protege",
        "doc_type": "working_paper",
        "access_conditions": "conditions lues le 2026-11-17 ; WP/OP reproduction soumise a autorisation ecrite ; texte non stocke",
        "peer_reviewed": False,
    },
    "imf": {
        "organization": "International Monetary Fund",
        "license_class": "public_protege",
        "doc_type": "rapport_institutionnel",
        "access_conditions": "conditions lues le 2026-11-17 ; copyright FMI, pas de copie systematique ; texte non stocke",
        "peer_reviewed": False,
    },
    "bis": {
        "organization": "Bank for International Settlements",
        "license_class": "public_protege",
        "doc_type": "working_paper",
        "access_conditions": "conditions lues le 2026-11-17 ; extraits limites (400 mots / 10 %) ; texte non stocke",
        "peer_reviewed": False,
    },
    "oecd": {
        "organization": "OECD",
        "license_class": "public_protege",
        "doc_type": "rapport_institutionnel",
        "access_conditions": "conditions lues le 2026-11-17 ; CC BY 4.0 a partir du 2024-07-01 ; texte non stocke",
        "peer_reviewed": False,
    },
    "eurostat": {
        "organization": "Eurostat",
        "license_class": "libre",
        "doc_type": "rapport_institutionnel",
        "access_conditions": "conditions lues le 2026-11-17 ; Decision 2011/833/EU, CC BY 4.0",
        "peer_reviewed": False,
    },
    "insee": {
        "organization": "INSEE",
        "license_class": "libre",
        "doc_type": "rapport_institutionnel",
        "access_conditions": "conditions lues le 2026-11-17 ; Licence Ouverte 2.0",
        "peer_reviewed": False,
    },
}


def parse_institutional_rss(payload: Any, source_id: str) -> dict:
    if source_id not in PROFILES:
        raise AssetError(INPUT_INVALID, f"pas de profil RSS pour {source_id}")
    if not isinstance(payload, str) or not payload.strip():
        raise AssetError(INPUT_INVALID, f"reponse {source_id} invalide")
    try:
        root = ET.fromstring(payload)
    except ET.ParseError as exc:
        raise AssetError(INPUT_INVALID, f"RSS {source_id} illisible") from exc
    item = _single_item(root, source_id)
    title = _item_text(item, "title") or _item_text(item, f"{ATOM}title")
    if not title:
        raise AssetError(INPUT_INVALID, f"titre {source_id} absent")
    link = _item_link(item)
    published = _item_date(item)
    authors = _item_authors(item)
    abstract = _item_text(item, "description") or _item_text(item, f"{ATOM}summary")
    language = _channel_language(root) or "autre"
    profile = PROFILES[source_id]
    license_class = profile["license_class"]
    if source_id == "oecd":
        license_class = "libre" if published >= OECD_CC_BY_START else "public_protege"
    external_ids: Dict[str, str] = {}
    add_id(external_ids, "url", canonical_url(link))
    return {
        "source_id": source_id,
        "title": " ".join(title.split()),
        "language": language,
        "published_on": published,
        "version_published_on": published,
        "license_class": license_class,
        "access_conditions": profile["access_conditions"],
        "doc_type": profile["doc_type"],
        "peer_reviewed": profile["peer_reviewed"],
        "external_ids": external_ids,
        "authors": authors,
        "organization": profile["organization"],
        "abstract": " ".join(abstract.split()) if abstract else None,
        "version_label": "v1",
    }


def parse_ecb(payload: Any) -> dict:
    return parse_institutional_rss(payload, "ecb")


def parse_imf(payload: Any) -> dict:
    return parse_institutional_rss(payload, "imf")


def parse_bis(payload: Any) -> dict:
    return parse_institutional_rss(payload, "bis")


def parse_oecd(payload: Any) -> dict:
    return parse_institutional_rss(payload, "oecd")


def parse_eurostat(payload: Any) -> dict:
    return parse_institutional_rss(payload, "eurostat")


def parse_insee(payload: Any) -> dict:
    return parse_institutional_rss(payload, "insee")


def _single_item(root: ET.Element, source_id: str) -> ET.Element:
    items = list(root.findall(".//item"))
    if not items:
        items = list(root.findall(f".//{ATOM}entry"))
    if not items:
        raise AssetError(
            PRECONDITION_FAILED,
            f"CK-LB-04 : identifiant non resolu aupres de {source_id}",
        )
    if len(items) != 1:
        raise AssetError(INPUT_INVALID, f"reponse {source_id} : un seul item attendu")
    return items[0]


def _item_text(item: ET.Element, tag: str) -> Optional[str]:
    text = item.findtext(tag)
    if text and text.strip():
        return text.strip()
    return None


def _item_link(item: ET.Element) -> str:
    link = _item_text(item, "link")
    if link:
        return link
    atom_link = item.find(f"{ATOM}link")
    if atom_link is not None and atom_link.get("href"):
        return atom_link.get("href") or ""
    guid = _item_text(item, "guid") or _item_text(item, f"{ATOM}id")
    if guid:
        return guid
    raise AssetError(INPUT_INVALID, "lien de publication absent")


def _item_date(item: ET.Element) -> date:
    raw = (
        _item_text(item, "pubDate")
        or _item_text(item, f"{ATOM}published")
        or _item_text(item, f"{ATOM}updated")
    )
    if not raw:
        raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : date de publication absente")
    try:
        parsed = parsedate_to_datetime(raw)
    except (TypeError, ValueError, IndexError):
        parsed = None
    if parsed is not None:
        if parsed.tzinfo is None:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : date sans fuseau")
        return parsed.date()
    stamp = raw.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(stamp).date()
    except ValueError as exc:
        raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : date illisible") from exc


def _item_authors(item: ET.Element) -> List[str]:
    names: List[str] = []
    author = _item_text(item, "author")
    if author:
        names.append(author)
    for node in item.findall(f"{ATOM}author"):
        name = node.findtext(f"{ATOM}name")
        if name and name.strip():
            names.append(name.strip())
    creator = item.findtext("{http://purl.org/dc/elements/1.1/}creator")
    if creator and creator.strip():
        names.append(creator.strip())
    if not names:
        raise AssetError(INPUT_INVALID, "auteurs absents")
    return names


def _channel_language(root: ET.Element) -> Optional[str]:
    channel = root.find("channel")
    if channel is None:
        return None
    language = channel.findtext("language")
    if not language or not language.strip():
        return None
    token = language.strip().lower()
    if token.startswith("fr"):
        return "fr"
    if token.startswith("en"):
        return "en"
    return "autre"
