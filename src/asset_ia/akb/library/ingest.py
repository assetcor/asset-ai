"""Ingestion Library. Transport injecté ; OCR enregistré, pas d'appel réseau."""

from __future__ import annotations

import hashlib
import re
from decimal import Decimal
from typing import Any, Mapping, Optional, Tuple

from asset_ia.akb.library.adapters import PARSERS
from asset_ia.akb.library.extract import extract_native_pdf, has_native_text
from asset_ia.akb.library.store import TEXT_OK, ResearchLibrary
from asset_ia.errors import (
    INPUT_INVALID,
    NON_CONVERGENCE,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)
from asset_ia.governance.store import LICENSE_CLASSES
from asset_ia.values import reject_floats

_NUMERIC = re.compile(r"-?\d+(?:[.,]\d+)?")


class RecordedClient:
    """Réponses enregistrées. Remplace l'HTTP tant que les API ne sont pas branchées."""

    def __init__(self, records: Mapping[Tuple[str, str], Any]) -> None:
        self.records = dict(records)

    def fetch(self, source_id: str, identifier: str) -> Any:
        key = (source_id, identifier)
        if key not in self.records:
            raise AssetError(
                PRECONDITION_FAILED,
                f"CK-LB-04 : identifiant non résolu auprès de {source_id}",
            )
        raw = self.records[key]
        if isinstance(raw, dict) and raw.get("status") == "rate_limited":
            raise AssetError(
                NON_CONVERGENCE,
                "CK-LB-13 : limite de debit de la source",
                alternative="attendre puis reessayer",
            )
        return raw


class RecordedOcr:
    """Textes OCR enregistrés. Remplace Mistral OCR tant que l'alias n'est pas confirmé."""

    def __init__(self, records: Mapping[str, dict]) -> None:
        self.records = dict(records)

    def extract(self, pdf_bytes: bytes) -> dict:
        digest = hashlib.sha256(bytes(pdf_bytes)).hexdigest()
        if digest not in self.records:
            raise AssetError(PRECONDITION_FAILED, "OCR : empreinte sans enregistrement")
        raw = self.records[digest]
        if not isinstance(raw, dict):
            raise AssetError(INPUT_INVALID, "CK-LB-05 : sortie OCR invalide")
        reject_floats(raw, "ocr")
        text = raw.get("text")
        if not isinstance(text, str) or not text.strip():
            raise AssetError(INPUT_INVALID, "CK-LB-05 : texte OCR vide")
        if "extraction_confidence" not in raw:
            raise AssetError(INPUT_INVALID, "CK-LB-05 : OCR sans confiance")
        confidence = Decimal(str(raw["extraction_confidence"]))
        numbers = _NUMERIC.findall(text)
        reject_floats(numbers, "ocr.numbers")
        return {
            "text": text,
            "extraction_method": "ocr",
            "extraction_confidence": confidence,
            "numeric_verified": False,
            "unverified_numerics": numbers,
        }


def ingest_metadata(
    library: ResearchLibrary,
    client: Any,
    *,
    source_id: str,
    identifier: str,
    actor: str = "source_adapter",
) -> dict:
    library.governance.get_source(source_id)
    parser = PARSERS.get(source_id)
    if parser is None:
        raise AssetError(INPUT_INVALID, f"pas d'adaptateur pour {source_id}")
    raw = client.fetch(source_id, identifier)
    record = parser(raw)
    existing = library.find_by_ids(record["external_ids"])
    if existing is not None:
        return library.attach_identifiers(
            existing["document_id"],
            record["external_ids"],
            actor=actor,
        )
    return library.create_document(
        actor=actor,
        source_id=source_id,
        title=record["title"],
        language=record["language"],
        published_on=record["published_on"],
        version_published_on=record["version_published_on"],
        license_class=record["license_class"],
        doc_type=record["doc_type"],
        access_conditions=record["access_conditions"],
        external_ids=record["external_ids"],
        authors=record["authors"],
        organization=record.get("organization"),
        abstract=record.get("abstract"),
        peer_reviewed=record.get("peer_reviewed"),
        version_label=record.get("version_label") or "v1",
    )


def ingest_native_pdf(
    library: ResearchLibrary,
    pdf_bytes: bytes,
    *,
    actor: str = "source_adapter",
    license_class: str,
    **fields,
) -> dict:
    if not license_class or license_class not in LICENSE_CLASSES:
        raise AssetError(INPUT_INVALID, "CK-LB-01 : classe de licence obligatoire")
    if license_class == "restreint":
        raise AssetError(OUT_OF_DOMAIN, "document restreint refusé au départ (ADR-0011)")
    if license_class not in TEXT_OK:
        raise AssetError(OUT_OF_DOMAIN, "CK-LB-07 : texte intégral hors classe autorisée")
    extract_native_pdf(pdf_bytes)
    digest = hashlib.sha256(bytes(pdf_bytes)).hexdigest()
    if library.find_by_hash(digest) is not None:
        raise AssetError(PRECONDITION_FAILED, "CK-LB-03 : empreinte déjà enregistrée")
    stored = library.create_document(
        actor=actor,
        license_class=license_class,
        **fields,
    )
    return library.store_native_pdf(stored["document_id"], pdf_bytes, actor=actor)


def ingest_pdf(
    library: ResearchLibrary,
    pdf_bytes: bytes,
    *,
    actor: str = "source_adapter",
    license_class: str,
    ocr_client: Optional[RecordedOcr] = None,
    **fields,
) -> dict:
    if not license_class or license_class not in LICENSE_CLASSES:
        raise AssetError(INPUT_INVALID, "CK-LB-01 : classe de licence obligatoire")
    if license_class == "restreint":
        raise AssetError(OUT_OF_DOMAIN, "document restreint refusé au départ (ADR-0011)")
    if license_class not in TEXT_OK:
        raise AssetError(OUT_OF_DOMAIN, "CK-LB-07 : texte intégral hors classe autorisée")
    digest = hashlib.sha256(bytes(pdf_bytes)).hexdigest()
    if library.find_by_hash(digest) is not None:
        raise AssetError(PRECONDITION_FAILED, "CK-LB-03 : empreinte déjà enregistrée")
    if has_native_text(pdf_bytes):
        extracted = extract_native_pdf(pdf_bytes)
    else:
        if ocr_client is None:
            raise AssetError(
                PRECONDITION_FAILED,
                "PDF sans texte natif ; OCR requis (alias ocr non confirmé)",
            )
        extracted = ocr_client.extract(pdf_bytes)
    stored = library.create_document(
        actor=actor,
        license_class=license_class,
        **fields,
    )
    return library.store_extracted_pdf(
        stored["document_id"],
        pdf_bytes,
        actor=actor,
        extracted=extracted,
    )
