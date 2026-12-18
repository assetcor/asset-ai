"""Parseur Marketaux news (api.marketaux.com/v1/news/all). Metadonnees seulement."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List

from asset_ia.akb.library.identifiers import add_id, canonical_url
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError


def parse_marketaux(payload: Any) -> dict:
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "reponse Marketaux invalide")
    data = payload.get("data")
    if not isinstance(data, list) or not data:
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non resolu aupres de marketaux",
        )
    if len(data) != 1:
        raise AssetError(INPUT_INVALID, "reponse Marketaux : un seul article attendu")
    article = data[0]
    if not isinstance(article, dict):
        raise AssetError(INPUT_INVALID, "article Marketaux invalide")
    title = article.get("title")
    if not isinstance(title, str) or not title.strip():
        raise AssetError(INPUT_INVALID, "titre Marketaux absent")
    url = article.get("url")
    if not isinstance(url, str) or not url.strip():
        raise AssetError(INPUT_INVALID, "url Marketaux absente")
    published = _published(article.get("published_at"))
    language = article.get("language")
    language = str(language).strip() if language else "autre"
    source = article.get("source")
    organization = source.strip() if isinstance(source, str) and source.strip() else None
    authors: List[str] = [organization] if organization else []
    external_ids: Dict[str, str] = {}
    add_id(external_ids, "url", canonical_url(url.strip()))
    return {
        "source_id": "marketaux",
        "title": title.strip(),
        "language": language,
        "published_on": published,
        "version_published_on": published,
        "license_class": "restreint",
        "access_conditions": "conditions lues le 2026-11-17 ; TOS Marketaux, usage non commercial ; titre, date, lien ; texte non stocke",
        "doc_type": "presse",
        "peer_reviewed": False,
        "external_ids": external_ids,
        "authors": authors,
        "organization": organization,
        "abstract": None,
        "version_label": "v1",
    }


def _published(value: Any) -> date:
    if not isinstance(value, str) or not value.strip():
        raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : published_at absente")
    text = value.strip().replace("Z", "+00:00")
    if "T" in text:
        try:
            return datetime.fromisoformat(text).date()
        except ValueError as exc:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : published_at illisible") from exc
    parts = text.split("-")
    if len(parts) < 3:
        raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : published_at incomplete")
    try:
        return date.fromisoformat(text[:10])
    except ValueError as exc:
        raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : published_at illisible") from exc
