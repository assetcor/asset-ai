"""Parseur World Bank Documents API v3 (search.worldbank.org/api/v3/wds)."""

from __future__ import annotations

import json
from datetime import date, datetime
from typing import Any, Dict, Optional

from asset_ia.akb.library.identifiers import add_id, canonical_url
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError


def parse_worldbank(payload: Any) -> dict:
    data = _as_dict(payload)
    documents = data.get("documents")
    if not isinstance(documents, dict) or not documents:
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non resolu aupres de worldbank",
        )
    if len(documents) != 1:
        raise AssetError(INPUT_INVALID, "reponse World Bank : un seul document attendu")
    record = next(iter(documents.values()))
    if not isinstance(record, dict):
        raise AssetError(INPUT_INVALID, "document World Bank invalide")
    title = record.get("display_title")
    if not isinstance(title, str) or not title.strip():
        raise AssetError(INPUT_INVALID, "titre World Bank absent")
    published = _iso_date(record.get("docdt"), "docdt")
    url = record.get("url")
    if not isinstance(url, str) or not url.strip():
        raise AssetError(INPUT_INVALID, "url World Bank absente")
    abstract = _abstract(record.get("abstracts"))
    external_ids: Dict[str, str] = {}
    add_id(external_ids, "url", canonical_url(url.strip()))
    return {
        "source_id": "worldbank",
        "title": title.strip(),
        "language": "autre",
        "published_on": published,
        "version_published_on": published,
        "license_class": "public_protege",
        "access_conditions": "conditions lues le 2026-11-17 ; API Documents v3 non commerciale ; texte non stocke",
        "doc_type": "rapport_institutionnel",
        "peer_reviewed": False,
        "external_ids": external_ids,
        "authors": [],
        "organization": "World Bank",
        "abstract": abstract,
        "version_label": "v1",
    }


def _as_dict(payload: Any) -> dict:
    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except json.JSONDecodeError as exc:
            raise AssetError(INPUT_INVALID, "reponse World Bank invalide") from exc
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "reponse World Bank invalide")
    return payload


def _iso_date(value: Any, label: str) -> date:
    if not isinstance(value, str) or not value.strip():
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} absente")
    text = value.strip()
    if "T" in text:
        stamp = text.replace("Z", "+00:00")
        try:
            return datetime.fromisoformat(stamp).date()
        except ValueError as exc:
            raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} illisible") from exc
    parts = text.split("-")
    if len(parts) < 3:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} incomplete")
    try:
        return date.fromisoformat(text[:10])
    except ValueError as exc:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} illisible") from exc


def _abstract(raw: Any) -> Optional[str]:
    if not isinstance(raw, dict):
        return None
    text = raw.get("cdata!")
    if isinstance(text, str) and text.strip():
        return " ".join(text.split())
    return None
