"""Parseur SEC EDGAR submissions (data.sec.gov/submissions/CIK##########.json)."""

from __future__ import annotations

from datetime import date
from typing import Any, Dict

from asset_ia.akb.library.identifiers import add_id, canonical_url
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

EDGAR_FORMS = frozenset({"10-K", "10-Q", "8-K", "20-F", "40-F", "6-K"})


def parse_edgar(payload: Any) -> dict:
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "reponse EDGAR invalide")
    name = payload.get("name")
    cik = payload.get("cik")
    if not isinstance(name, str) or not name.strip():
        raise AssetError(INPUT_INVALID, "nom de declarant EDGAR absent")
    if not isinstance(cik, str) or not cik.strip():
        raise AssetError(INPUT_INVALID, "CIK EDGAR absent")
    filings = payload.get("filings")
    if not isinstance(filings, dict):
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non resolu aupres de edgar",
        )
    recent = filings.get("recent")
    if not isinstance(recent, dict):
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-LB-04 : identifiant non resolu aupres de edgar",
        )
    row = _one_filing(recent)
    form = row["form"]
    if form not in EDGAR_FORMS:
        raise AssetError(INPUT_INVALID, f"formulaire EDGAR non mappe : {form}")
    published = _full_date(row["filingDate"], "filingDate")
    accession = row["accessionNumber"]
    primary = row["primaryDocument"]
    url = _archive_url(cik, accession, primary)
    external_ids: Dict[str, str] = {}
    add_id(external_ids, "url", canonical_url(url))
    return {
        "source_id": "edgar",
        "title": f"{name.strip()} {form}",
        "language": "en",
        "published_on": published,
        "version_published_on": published,
        "license_class": "public_protege",
        "access_conditions": "conditions lues le 2026-11-17 ; depot public SEC ; User-Agent obligatoire ; texte non stocke ; XBRL hors Library",
        "doc_type": "document_officiel",
        "peer_reviewed": False,
        "external_ids": external_ids,
        "authors": [],
        "organization": name.strip(),
        "abstract": None,
        "version_label": "v1",
    }


def _one_filing(recent: dict) -> dict:
    required = ("accessionNumber", "filingDate", "form", "primaryDocument")
    for key in required:
        values = recent.get(key)
        if not isinstance(values, list) or not values:
            raise AssetError(
                PRECONDITION_FAILED,
                "CK-LB-04 : identifiant non resolu aupres de edgar",
            )
    lengths = [len(recent[key]) for key in required]
    if len(set(lengths)) != 1:
        raise AssetError(INPUT_INVALID, "colonnes EDGAR recent de longueurs distinctes")
    if lengths[0] != 1:
        raise AssetError(INPUT_INVALID, "reponse EDGAR : un seul depot attendu")
    row = {key: recent[key][0] for key in required}
    for key, value in row.items():
        if not isinstance(value, str) or not value.strip():
            raise AssetError(INPUT_INVALID, f"champ EDGAR {key} absent")
        row[key] = value.strip()
    return row


def _full_date(value: str, label: str) -> date:
    parts = value.split("-")
    if len(parts) < 3:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} incomplete")
    try:
        return date.fromisoformat(value[:10])
    except ValueError as exc:
        raise AssetError(PRECONDITION_FAILED, f"CK-LB-02 : {label} illisible") from exc


def _archive_url(cik: str, accession: str, primary: str) -> str:
    numeric = cik.lstrip("0") or "0"
    packed = accession.replace("-", "")
    return f"https://www.sec.gov/Archives/edgar/data/{numeric}/{packed}/{primary}"
