"""Parseur Crossref (api.crossref.org works). Schéma rest-api-doc api_format.md."""

from __future__ import annotations

from datetime import date
from typing import Any, Dict, List

from asset_ia.akb.library.identifiers import (
    add_id,
    nber_from_doi,
    normalize_doi,
    ssrn_from_doi,
)
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

CROSSREF_DOC_TYPES = {
    "journal-article": "article_revu",
}


def parse_crossref(payload: Any) -> dict:
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "réponse Crossref invalide")
    if payload.get("status") != "ok" or payload.get("message-type") != "work":
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non résolu auprès de Crossref",
        )
    message = payload.get("message")
    if not isinstance(message, dict):
        raise AssetError(INPUT_INVALID, "message Crossref absent")
    doi = normalize_doi(_text(message.get("DOI"), "DOI"))
    titles = message.get("title")
    if not isinstance(titles, list) or not titles or not str(titles[0]).strip():
        raise AssetError(INPUT_INVALID, "titre Crossref absent")
    work_type = _text(message.get("type"), "type")
    if work_type not in CROSSREF_DOC_TYPES:
        raise AssetError(INPUT_INVALID, f"type Crossref non mappé : {work_type}")
    published = _date_parts(message.get("issued"), "issued")
    version_date = published
    online = message.get("published-online")
    if online is not None:
        version_date = _date_parts(online, "published-online")
    posted = message.get("posted")
    if posted is not None:
        version_date = _date_parts(posted, "posted")
    language = message.get("language")
    language = str(language).strip() if language else "autre"
    authors = _authors(message.get("author"))
    license_url = _license_url(message.get("license"))
    conditions = "métadonnées ouvertes Crossref"
    if license_url:
        conditions = f"{conditions} ; licence article {license_url}"
    else:
        conditions = f"{conditions} ; licence article absente"
    external_ids: Dict[str, str] = {}
    add_id(external_ids, "doi", doi)
    add_id(external_ids, "nber", nber_from_doi(doi))
    add_id(external_ids, "ssrn", ssrn_from_doi(doi))
    url = message.get("URL")
    if isinstance(url, str) and url.strip():
        add_id(external_ids, "url", url.strip())
    organization = message.get("publisher")
    return {
        "source_id": "crossref",
        "title": str(titles[0]).strip(),
        "language": language,
        "published_on": published,
        "version_published_on": version_date,
        "license_class": "libre",
        "access_conditions": conditions,
        "doc_type": CROSSREF_DOC_TYPES[work_type],
        "peer_reviewed": True,
        "external_ids": external_ids,
        "authors": authors,
        "organization": organization.strip() if isinstance(organization, str) else None,
        "abstract": _optional_text(message.get("abstract")),
        "version_label": "v1",
    }


def _text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AssetError(INPUT_INVALID, f"{label} Crossref absent")
    return value.strip()


def _optional_text(value: Any) -> None:
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def _date_parts(blob: Any, label: str) -> date:
    if not isinstance(blob, dict):
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} absente")
    parts = blob.get("date-parts")
    if not isinstance(parts, list) or not parts or not isinstance(parts[0], list):
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} absente")
    ymd = parts[0]
    if len(ymd) < 3:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} incomplète")
    try:
        return date(int(ymd[0]), int(ymd[1]), int(ymd[2]))
    except (TypeError, ValueError) as exc:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} illisible") from exc


def _authors(raw: Any) -> List[str]:
    if not isinstance(raw, list) or not raw:
        raise AssetError(INPUT_INVALID, "auteurs Crossref absents")
    names = []
    for item in raw:
        if not isinstance(item, dict):
            raise AssetError(INPUT_INVALID, "auteur Crossref invalide")
        given = item.get("given") or ""
        family = item.get("family") or ""
        name = " ".join(part for part in (given, family) if part).strip()
        if not name:
            raise AssetError(INPUT_INVALID, "auteur Crossref sans nom")
        names.append(name)
    return names


def _license_url(raw: Any) -> None:
    if not isinstance(raw, list) or not raw:
        return None
    first = raw[0]
    if isinstance(first, dict) and isinstance(first.get("URL"), str):
        return first["URL"].strip() or None
    return None
