"""Parseur OpenAlex (api.openalex.org works). Schéma docs.openalex.org work-object."""

from __future__ import annotations

from datetime import date
from typing import Any, Dict, List, Optional

from asset_ia.akb.library.identifiers import (
    add_id,
    arxiv_from_url,
    nber_from_doi,
    nber_from_url,
    normalize_doi,
    normalize_openalex,
    ssrn_from_doi,
    ssrn_from_url,
)
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

OPENALEX_DOC_TYPES = {
    "article": "article_revu",
    "preprint": "preprint",
}


def parse_openalex(payload: Any) -> dict:
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "réponse OpenAlex invalide")
    if payload.get("error") or not payload.get("id"):
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non résolu auprès d'OpenAlex",
        )
    title = payload.get("title") or payload.get("display_name")
    if not isinstance(title, str) or not title.strip():
        raise AssetError(INPUT_INVALID, "titre OpenAlex absent")
    work_type = payload.get("type")
    if work_type not in OPENALEX_DOC_TYPES:
        raise AssetError(INPUT_INVALID, f"type OpenAlex non mappé : {work_type}")
    published = _iso_date(payload.get("publication_date"), "publication_date")
    language = payload.get("language")
    language = str(language).strip() if language else "autre"
    authors = _authors(payload.get("authorships"))
    external_ids: Dict[str, str] = {}
    add_id(external_ids, "openalex", normalize_openalex(str(payload["id"])))
    doi_raw = payload.get("doi")
    if isinstance(doi_raw, str) and doi_raw.strip():
        doi = normalize_doi(doi_raw)
        add_id(external_ids, "doi", doi)
        add_id(external_ids, "nber", nber_from_doi(doi))
        add_id(external_ids, "ssrn", ssrn_from_doi(doi))
    ids_blob = payload.get("ids")
    if isinstance(ids_blob, dict):
        oa = ids_blob.get("openalex")
        if isinstance(oa, str) and oa.strip():
            add_id(external_ids, "openalex", normalize_openalex(oa))
    _collect_locations(external_ids, payload.get("primary_location"))
    locations = payload.get("locations")
    if isinstance(locations, list):
        for location in locations:
            _collect_locations(external_ids, location)
    license_code = _license_code(payload.get("primary_location"))
    conditions = "données CC0 OpenAlex"
    if license_code:
        conditions = f"{conditions} ; licence copie {license_code}"
    else:
        conditions = f"{conditions} ; licence copie absente"
    organization = _organization(payload.get("primary_location"))
    return {
        "source_id": "openalex",
        "title": title.strip(),
        "language": language,
        "published_on": published,
        "version_published_on": published,
        "license_class": "libre",
        "access_conditions": conditions,
        "doc_type": OPENALEX_DOC_TYPES[work_type],
        "peer_reviewed": work_type == "article",
        "external_ids": external_ids,
        "authors": authors,
        "organization": organization,
        "abstract": None,
        "version_label": "v1",
    }


def _iso_date(value: Any, label: str) -> date:
    if not isinstance(value, str) or len(value) < 10:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} absente ou incomplète")
    try:
        return date.fromisoformat(value[:10])
    except ValueError as exc:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} illisible") from exc


def _authors(raw: Any) -> List[str]:
    if not isinstance(raw, list) or not raw:
        raise AssetError(INPUT_INVALID, "auteurs OpenAlex absents")
    names = []
    for item in raw:
        if not isinstance(item, dict):
            raise AssetError(INPUT_INVALID, "auteur OpenAlex invalide")
        author = item.get("author")
        if not isinstance(author, dict):
            raise AssetError(INPUT_INVALID, "auteur OpenAlex invalide")
        name = author.get("display_name")
        if not isinstance(name, str) or not name.strip():
            raise AssetError(INPUT_INVALID, "auteur OpenAlex sans nom")
        names.append(name.strip())
    return names


def _collect_locations(ids: Dict[str, str], location: Any) -> None:
    if not isinstance(location, dict):
        return
    landing = location.get("landing_page_url")
    if isinstance(landing, str) and landing.strip():
        add_id(ids, "arxiv", arxiv_from_url(landing))
        add_id(ids, "nber", nber_from_url(landing))
        add_id(ids, "ssrn", ssrn_from_url(landing))
    loc_doi = location.get("doi")
    if isinstance(loc_doi, str) and loc_doi.strip():
        doi = normalize_doi(loc_doi)
        if "doi" not in ids:
            add_id(ids, "doi", doi)
        add_id(ids, "nber", nber_from_doi(doi))
        add_id(ids, "ssrn", ssrn_from_doi(doi))


def _license_code(location: Any) -> Optional[str]:
    if isinstance(location, dict) and isinstance(location.get("license"), str):
        code = location["license"].strip()
        return code or None
    return None


def _organization(location: Any) -> Optional[str]:
    if not isinstance(location, dict):
        return None
    source = location.get("source")
    if isinstance(source, dict) and isinstance(source.get("display_name"), str):
        name = source["display_name"].strip()
        return name or None
    return None
