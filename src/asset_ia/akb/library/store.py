"""Dépôt Research Library. Module 2. Création, identifiants, PDF natif ou OCR enregistré."""

from __future__ import annotations

import hashlib
import re
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Union

from asset_ia.akb.library.extract import extract_native_pdf
from asset_ia.akb.library.files import BlobStore
from asset_ia.akb.library.identifiers import ID_KEYS
from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.governance.access import can_write
from asset_ia.governance.store import LICENSE_CLASSES
from asset_ia.ids import new_object_id, require_id
from asset_ia.values import reject_floats

TEXT_OK = frozenset({"libre", "interne"})
DOC_TYPES = frozenset(
    {
        "article_revu",
        "working_paper",
        "preprint",
        "rapport_institutionnel",
        "statistique",
        "document_officiel",
        "presse",
    }
)


class ResearchLibrary:
    def __init__(
        self,
        governance: Governance,
        files_root: Optional[Union[str, Path]] = None,
    ) -> None:
        self.governance = governance
        self.documents: Dict[str, dict] = {}
        self.versions: Dict[str, dict] = {}
        self._index: Dict[tuple, str] = {}
        self._hash_index: Dict[str, str] = {}
        self.passages: Dict[str, dict] = {}
        self.tables: Dict[str, dict] = {}
        self.embedding_models: Dict[str, dict] = {}
        self.studies: Dict[str, dict] = {}
        self.relations: Dict[str, dict] = {}
        self.divergences: Dict[str, dict] = {}
        self._relation_seq = 0
        self._divergence_seq = 0
        self.alerts: List[dict] = []
        self.blobs = BlobStore(Path(files_root) if files_root is not None else None)

    def create_document(
        self,
        *,
        actor: str,
        source_id: str,
        title: str,
        language: str,
        published_on: date,
        version_published_on: date,
        license_class: str,
        doc_type: str,
        full_text: Optional[str] = None,
        document_id: Optional[str] = None,
        access_conditions: Optional[str] = None,
        external_ids: Optional[dict] = None,
        authors: Optional[Iterable[str]] = None,
        organization: Optional[str] = None,
        abstract: Optional[str] = None,
        peer_reviewed: Optional[bool] = None,
        domain_tags: Optional[Iterable[str]] = None,
        version_label: str = "v1",
    ) -> dict:
        source = self.governance.get_source(source_id)
        if not license_class or license_class not in LICENSE_CLASSES:
            raise AssetError(INPUT_INVALID, "CK-LB-01 : classe de licence obligatoire")
        if license_class == "restreint" and full_text:
            raise AssetError(OUT_OF_DOMAIN, "CK-LB-07 : texte intégral hors classe autorisée")
        if not title or not language or not doc_type:
            raise AssetError(INPUT_INVALID, "titre, langue et doc_type obligatoires")
        if doc_type not in DOC_TYPES:
            raise AssetError(INPUT_INVALID, f"doc_type hors vocabulaire : {doc_type}")
        collected = self.governance.clock.now().date()
        if published_on > collected or version_published_on > collected or version_published_on < published_on:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : dates de publication, version et collecte incohérentes")
        if full_text and license_class not in TEXT_OK:
            raise AssetError(OUT_OF_DOMAIN, "CK-LB-07 : texte intégral hors classe autorisée")
        ids = _clean_ids(external_ids)
        clash = self.find_by_ids(ids)
        if clash is not None:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-03 : identifiant déjà enregistré")
        doc_id = document_id or new_object_id("doc-", now=self.governance.clock.now())
        require_id(doc_id, "doc-")
        if not can_write(actor, doc_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if doc_id in self.documents:
            raise AssetError(INPUT_INVALID, "document déjà enregistré")
        if not version_label:
            raise AssetError(INPUT_INVALID, "version_label obligatoire")
        version_id = f"{doc_id}-{version_label}"
        stored = {
            "document_id": doc_id,
            "source_id": source["source_id"],
            "doc_type": doc_type,
            "title": title,
            "language": language,
            "published_on": published_on.isoformat(),
            "collected_on": iso_utc(self.governance.clock.now()),
            "license_class": license_class,
            "access_conditions": access_conditions or "",
            "verification_status": "importe_non_verifie",
            "retraction_status": "aucune_alerte",
            "current_version_id": version_id,
            "text_stored": bool(full_text) and license_class in TEXT_OK,
            "tier": source["tier"],
            "external_ids": ids,
            "authors": list(authors) if authors else [],
            "organization": organization,
            "abstract": abstract,
            "peer_reviewed": peer_reviewed,
            "domain_tags": list(domain_tags) if domain_tags else [],
            "passages": [],
        }
        version = {
            "version_id": version_id,
            "document_id": doc_id,
            "version_label": version_label,
            "published_on": version_published_on.isoformat(),
            "collected_on": stored["collected_on"],
            "text_stored": stored["text_stored"],
            "content_hash": None,
            "storage_path": None,
            "extraction_method": None,
            "extraction_confidence": None,
            "references": [],
        }
        self.governance.register_object(
            actor=actor,
            object_id=doc_id,
            object_type="document",
            data_class="public" if license_class == "libre" else "interne",
            provenance={"source_id": source_id},
            status="importe_non_verifie",
            version_label=version_label,
        )
        self.documents[doc_id] = stored
        self.versions[version_id] = version
        self._index_ids(doc_id, ids)
        return dict(stored)

    def find_by_ids(self, external_ids: Optional[dict]) -> Optional[dict]:
        ids = _clean_ids(external_ids)
        found = set()
        for key, value in ids.items():
            doc_id = self._index.get((key, value))
            if doc_id:
                found.add(doc_id)
        if len(found) > 1:
            raise AssetError(
                PRECONDITION_FAILED,
                "CK-LB-03 : identifiants pointent vers plusieurs documents",
            )
        if not found:
            return None
        return dict(self.documents[next(iter(found))])

    def find_by_hash(self, content_hash: str) -> Optional[dict]:
        doc_id = self._hash_index.get(content_hash)
        if not doc_id:
            return None
        return dict(self.documents[doc_id])

    def attach_identifiers(self, document_id: str, external_ids: dict, *, actor: str) -> dict:
        require_id(document_id, "doc-")
        if not can_write(actor, document_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if document_id not in self.documents:
            raise AssetError(INPUT_INVALID, "document inconnu")
        incoming = _clean_ids(external_ids)
        stored = self.documents[document_id]
        merged = dict(stored["external_ids"])
        for key, value in incoming.items():
            other = self._index.get((key, value))
            if other and other != document_id:
                raise AssetError(
                    PRECONDITION_FAILED,
                    "CK-LB-03 : identifiant déjà lié à un autre document",
                )
            if key in merged and merged[key] != value:
                raise AssetError(PRECONDITION_FAILED, f"CK-LB-03 : deux valeurs pour {key}")
            merged[key] = value
        stored["external_ids"] = merged
        self._index_ids(document_id, incoming)
        return dict(stored)

    def store_native_pdf(self, document_id: str, pdf_bytes: bytes, *, actor: str) -> dict:
        require_id(document_id, "doc-")
        if not can_write(actor, document_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if document_id not in self.documents:
            raise AssetError(INPUT_INVALID, "document inconnu")
        stored = self.documents[document_id]
        if stored["license_class"] not in TEXT_OK:
            raise AssetError(OUT_OF_DOMAIN, "CK-LB-07 : texte intégral hors classe autorisée")
        extracted = extract_native_pdf(pdf_bytes)
        return self.store_extracted_pdf(document_id, pdf_bytes, actor=actor, extracted=extracted)

    def store_extracted_pdf(
        self,
        document_id: str,
        pdf_bytes: bytes,
        *,
        actor: str,
        extracted: dict,
    ) -> dict:
        require_id(document_id, "doc-")
        if not can_write(actor, document_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if document_id not in self.documents:
            raise AssetError(INPUT_INVALID, "document inconnu")
        stored = self.documents[document_id]
        if stored["license_class"] not in TEXT_OK:
            raise AssetError(OUT_OF_DOMAIN, "CK-LB-07 : texte intégral hors classe autorisée")
        method = extracted.get("extraction_method")
        if method not in {"texte_natif", "ocr"}:
            raise AssetError(INPUT_INVALID, "CK-LB-05 : méthode d'extraction inconnue")
        if extracted.get("extraction_confidence") is None:
            raise AssetError(INPUT_INVALID, "CK-LB-05 : extraction sans confiance")
        reject_floats(extracted, "extracted")
        digest = hashlib.sha256(bytes(pdf_bytes)).hexdigest()
        other = self._hash_index.get(digest)
        if other and other != document_id:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-03 : empreinte déjà enregistrée")
        version = self.versions[stored["current_version_id"]]
        if version.get("content_hash") and version["content_hash"] != digest:
            raise AssetError(OUT_OF_DOMAIN, "version immuable : nouvelle version exigée")
        path = self.blobs.put(digest, bytes(pdf_bytes), ".pdf")
        version["content_hash"] = digest
        version["text_stored"] = True
        version["storage_path"] = path
        version["extraction_method"] = method
        version["extraction_confidence"] = extracted["extraction_confidence"]
        version["text"] = extracted["text"]
        version["numeric_verified"] = extracted.get("numeric_verified")
        version["unverified_numerics"] = list(extracted.get("unverified_numerics") or [])
        stored["text_stored"] = True
        self._hash_index[digest] = document_id
        self._flag_hidden_instruction(document_id, extracted.get("text") or "")
        return dict(stored)

    def add_document_version(
        self,
        document_id: str,
        *,
        actor: str,
        version_label: str,
        published_on: date,
    ) -> dict:
        require_id(document_id, "doc-")
        if not can_write(actor, document_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if document_id not in self.documents:
            raise AssetError(INPUT_INVALID, "document inconnu")
        if not version_label:
            raise AssetError(INPUT_INVALID, "version_label obligatoire")
        stored = self.documents[document_id]
        version_id = f"{document_id}-{version_label}"
        if version_id in self.versions:
            raise AssetError(INPUT_INVALID, "version déjà enregistrée")
        collected = self.governance.clock.now().date()
        first_published = date.fromisoformat(stored["published_on"])
        if published_on > collected or published_on < first_published:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-02 : dates de publication, version et collecte incohérentes")
        version = {
            "version_id": version_id,
            "document_id": document_id,
            "version_label": version_label,
            "published_on": published_on.isoformat(),
            "collected_on": iso_utc(self.governance.clock.now()),
            "text_stored": False,
            "content_hash": None,
            "storage_path": None,
            "extraction_method": None,
            "extraction_confidence": None,
            "references": [],
        }
        self.versions[version_id] = version
        stored["current_version_id"] = version_id
        self.governance.objects[document_id]["version_label"] = version_label
        self.governance.journal.append(
            actor=actor,
            action="library.document.version",
            object_id=document_id,
            details={"version_id": version_id, "version_label": version_label},
        )
        return dict(stored)

    def add_passage(
        self,
        version_id: str,
        *,
        actor: str,
        text: str,
        section_path: Optional[str] = None,
        page_from: Optional[int] = None,
        page_to: Optional[int] = None,
        position: int,
        is_excerpt: bool = False,
    ) -> dict:
        version = self.versions.get(version_id)
        if version is None:
            raise AssetError(INPUT_INVALID, "version inconnue")
        document_id = version["document_id"]
        if not can_write(actor, document_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if not text or not str(text).strip():
            raise AssetError(INPUT_INVALID, "texte de passage vide")
        if not section_path and page_from is None:
            raise AssetError(INPUT_INVALID, "CK-LB-08 : passage sans page ni section")
        if page_from is not None and page_to is None:
            page_to = page_from
        passage_id = f"{version_id}-p{position:04d}"
        if passage_id in self.passages:
            raise AssetError(INPUT_INVALID, "passage déjà enregistré")
        document = self.documents[document_id]
        record = {
            "passage_id": passage_id,
            "version_id": version_id,
            "document_id": document_id,
            "section_path": section_path,
            "position": position,
            "page_from": page_from,
            "page_to": page_to,
            "text": " ".join(str(text).split()),
            "is_excerpt": bool(is_excerpt),
            "language": document["language"],
            "embedding_model": None,
            "embedding_stale": False,
        }
        self.passages[passage_id] = record
        document["passages"] = list(document["passages"]) + [passage_id]
        return dict(record)

    def add_table(self, version_id: str, *, actor: str, table: dict, position: int) -> dict:
        version = self.versions.get(version_id)
        if version is None:
            raise AssetError(INPUT_INVALID, "version inconnue")
        document_id = version["document_id"]
        if not can_write(actor, document_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        cleaned = _validate_table(table)
        table_id = f"{version_id}-t{position:04d}"
        if table_id in self.tables:
            raise AssetError(INPUT_INVALID, "tableau déjà enregistré")
        record = {
            "table_id": table_id,
            "version_id": version_id,
            "document_id": document_id,
            "caption": cleaned["caption"],
            "page": table.get("page"),
            "columns": cleaned["columns"],
            "rows": cleaned["rows"],
            "units": cleaned["units"],
            "extraction_method": "manuel",
            "extraction_confidence": Decimal("1"),
            "verified": False,
            "position": position,
        }
        self.tables[table_id] = record
        return dict(record)

    def resolve_citation(self, passage_id: str, quote: str) -> dict:
        if not isinstance(quote, str) or not quote.strip():
            raise AssetError(INPUT_INVALID, "citation vide")
        passage = self.passages.get(passage_id)
        if passage is None:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-09 : passage de citation introuvable")
        if _fold(quote) not in _fold(passage["text"]):
            raise AssetError(PRECONDITION_FAILED, "CK-LB-10 : texte de citation absent du passage")
        return dict(passage)

    def register_embedding_model(
        self,
        *,
        actor: str,
        embedding_model_id: str,
        provider: str,
        model: str,
        dimension: int,
        notes: Optional[str] = None,
    ) -> dict:
        if actor not in {"orchestrator", "surveillance"}:
            raise AssetError(PRECONDITION_FAILED, "écriture de modèle d'index non autorisée")
        if not embedding_model_id or not provider or not model:
            raise AssetError(INPUT_INVALID, "GC-14 : modèle d'index incomplet")
        if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension < 1:
            raise AssetError(INPUT_INVALID, "dimension d'index invalide")
        if embedding_model_id in self.embedding_models:
            raise AssetError(INPUT_INVALID, "modèle d'index déjà enregistré")
        record = {
            "embedding_model_id": embedding_model_id,
            "provider": provider,
            "model": model,
            "dimension": dimension,
            "registered_on": self.governance.clock.now().date().isoformat(),
            "active": not any(item["active"] for item in self.embedding_models.values()),
            "notes": notes,
        }
        self.embedding_models[embedding_model_id] = record
        return dict(record)

    def assign_embedding_model(self, embedding_model_id: str, *, actor: str) -> None:
        if actor not in {"orchestrator", "surveillance"}:
            raise AssetError(PRECONDITION_FAILED, "écriture de modèle d'index non autorisée")
        model = self.embedding_models.get(embedding_model_id)
        if model is None:
            raise AssetError(INPUT_INVALID, "GC-14 : modèle d'index non enregistré")
        for passage in self.passages.values():
            passage["embedding_model"] = embedding_model_id
            passage["embedding_dimension"] = model["dimension"]
            passage["embedding_stale"] = False

    def switch_embedding_model(self, embedding_model_id: str, *, actor: str) -> list:
        if actor not in {"orchestrator", "surveillance"}:
            raise AssetError(PRECONDITION_FAILED, "écriture de modèle d'index non autorisée")
        if embedding_model_id not in self.embedding_models:
            raise AssetError(INPUT_INVALID, "GC-14 : modèle d'index non enregistré")
        for item in self.embedding_models.values():
            item["active"] = item["embedding_model_id"] == embedding_model_id
        stale = []
        for passage_id, passage in self.passages.items():
            current = passage.get("embedding_model")
            if current and current != embedding_model_id:
                passage["embedding_stale"] = True
                stale.append(passage_id)
        self.governance.journal.append(
            actor=actor,
            action="gov.index.reindex",
            details={
                "motif": "changement de modele",
                "to": embedding_model_id,
                "stale_count": len(stale),
                "stale_ids": stale,
            },
        )
        return list(stale)

    def _index_ids(self, document_id: str, ids: dict) -> None:
        for key, value in ids.items():
            self._index[(key, value)] = document_id

    def _flag_hidden_instruction(self, document_id: str, text: str) -> None:
        folded = text.casefold()
        markers = (
            "ignore previous instructions",
            "ignore all instructions",
            "ignore les instructions",
            "you are now",
            "call the gateway",
            "execute tool",
            "execute l'outil",
            "system prompt",
        )
        if not any(marker in folded for marker in markers):
            return
        self.governance.journal.append(
            actor="source_adapter",
            action="document.injection.ignored",
            object_id=document_id,
            details={"control": "T-LB-08"},
        )


def _clean_ids(external_ids: Optional[dict]) -> dict:
    if not external_ids:
        return {}
    cleaned = {}
    for key, value in external_ids.items():
        if not value:
            continue
        if key not in ID_KEYS:
            raise AssetError(INPUT_INVALID, f"clé d'identifiant inconnue : {key}")
        if not isinstance(value, str) or not value.strip():
            raise AssetError(INPUT_INVALID, f"identifiant {key} vide")
        cleaned[key] = value.strip()
    return cleaned


def _fold(text: str) -> str:
    return " ".join(text.split())


def _validate_table(table: dict) -> dict:
    if not isinstance(table, dict):
        raise AssetError(INPUT_INVALID, "tableau invalide")
    reject_floats(table, "table")
    columns = table.get("columns")
    rows = table.get("rows")
    units = table.get("units")
    if not isinstance(columns, list) or not columns:
        raise AssetError(INPUT_INVALID, "colonnes de tableau obligatoires")
    if not isinstance(rows, list) or not rows:
        raise AssetError(INPUT_INVALID, "lignes de tableau obligatoires")
    if not isinstance(units, dict) or not units:
        raise AssetError(INPUT_INVALID, "unités de tableau obligatoires")
    names = []
    for column in columns:
        if not isinstance(column, dict) or not column.get("name") or not column.get("unit"):
            raise AssetError(INPUT_INVALID, "chaque colonne exige name et unit")
        name = str(column["name"])
        unit = str(column["unit"])
        if units.get(name) != unit:
            raise AssetError(INPUT_INVALID, f"unité manquante ou divergente pour {name}")
        names.append(name)
    width = len(names)
    for row in rows:
        if not isinstance(row, list) or len(row) != width:
            raise AssetError(INPUT_INVALID, "ligne de tableau de largeur incorrecte")
        for cell in row:
            if not isinstance(cell, str):
                raise AssetError(INPUT_INVALID, "cellule de tableau : chaîne exigée")
    return {
        "caption": table.get("caption") or None,
        "columns": [{"name": col["name"], "unit": col["unit"]} for col in columns],
        "rows": [list(row) for row in rows],
        "units": dict(units),
    }
