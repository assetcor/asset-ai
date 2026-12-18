"""Recherche Library : filtres et plein texte. Pas de vecteur (V-LB-02)."""

from __future__ import annotations

import re
import unicodedata
from datetime import date
from typing import Iterable, List, Optional, Sequence

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

MODES = frozenset({"fts", "hybrid", "vector"})
_TOKEN = re.compile(r"[a-z0-9]+(?:\.[a-z0-9]+)*")


def search(library: ResearchLibrary, query: dict) -> dict:
    if not isinstance(query, dict):
        raise AssetError(INPUT_INVALID, "requête invalide")
    text = query.get("text")
    if not isinstance(text, str) or not text.strip():
        raise AssetError(INPUT_INVALID, "texte de requête obligatoire")
    mode = query.get("mode")
    if mode not in MODES:
        raise AssetError(INPUT_INVALID, "mode de recherche inconnu")
    if mode == "vector":
        raise AssetError(
            PRECONDITION_FAILED,
            "index vectoriel non disponible (V-LB-02)",
        )
    k = query.get("k")
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise AssetError(INPUT_INVALID, "k obligatoire et entier positif")
    filters = query.get("filters")
    if not isinstance(filters, dict):
        raise AssetError(INPUT_INVALID, "filtres obligatoires")
    statuses = filters.get("verification_status")
    if not isinstance(statuses, list) or not statuses:
        raise AssetError(INPUT_INVALID, "filtre de statut obligatoire")
    languages = query.get("languages")
    if languages is not None:
        if not isinstance(languages, list) or not languages:
            raise AssetError(INPUT_INVALID, "languages invalide")
    exclude_retracted = filters.get("exclude_retracted", True)
    tokens = _tokens(text)
    if not tokens:
        raise AssetError(INPUT_INVALID, "requête sans terme indexable")
    candidates = []
    sources = set()
    for passage in library.passages.values():
        document = library.documents[passage["document_id"]]
        if not _passes_filters(document, passage, filters, languages, exclude_retracted):
            continue
        sources.add(document["source_id"])
        candidates.append((passage, document))
    ranked: List[dict] = []
    for passage, document in candidates:
        haystack = _fold(passage["text"])
        matched = sum(1 for token in tokens if token in haystack)
        if matched == len(tokens):
            ranked.append(_passage_hit(passage, document, matched, len(tokens)))
    for table in library.tables.values():
        document = library.documents[table["document_id"]]
        dummy = {
            "language": document["language"],
            "document_id": document["document_id"],
        }
        if not _passes_filters(document, dummy, filters, languages, exclude_retracted):
            continue
        sources.add(document["source_id"])
        blob = _fold(" ".join(_table_cells(table)))
        matched = sum(1 for token in tokens if token in blob)
        if matched == len(tokens):
            ranked.append(_table_hit(table, document, tokens, matched, len(tokens)))
    seen_docs = {item["document_id"] for item in ranked}
    for document in library.documents.values():
        if document["document_id"] in seen_docs:
            continue
        if document.get("passages"):
            continue
        dummy = {"language": document["language"], "document_id": document["document_id"]}
        if not _passes_filters(document, dummy, filters, languages, exclude_retracted):
            continue
        sources.add(document["source_id"])
        haystack = _fold(document["title"])
        matched = sum(1 for token in tokens if token in haystack)
        if matched == len(tokens):
            ranked.append(_metadata_hit(document, matched, len(tokens)))
    ranked.sort(
        key=lambda item: (
            -item["scores"]["fts_matched"],
            item.get("passage_id") or item.get("table_id") or item["document_id"],
        )
    )
    warnings = ["index vectoriel non branché (V-LB-02)"]
    shown = ranked[:k]
    for item in shown:
        if item["document"].get("doc_type") in {"working_paper", "preprint"}:
            if item["document"].get("peer_reviewed") is False:
                warnings.append("working paper non évalué par les pairs")
                break
    if any(item["document"]["tier"] == 5 for item in shown):
        warnings.append("niveau T5 ; corroboration exigee")
    if any(item["document"]["tier"] == 4 for item in shown):
        warnings.append("niveau T4 ; source d'entreprise interessee")
    return {
        "coverage": {
            "sources_queried": sorted(sources),
            "last_harvest": None,
            "candidates": len(candidates),
            "vector_index": "non_branche",
        },
        "results": ranked[:k],
        "warnings": warnings,
    }


def _passes_filters(
    document: dict,
    passage: dict,
    filters: dict,
    languages: Optional[Sequence[str]],
    exclude_retracted: bool,
) -> bool:
    statuses = filters["verification_status"]
    if document["verification_status"] not in statuses:
        return False
    if exclude_retracted and document.get("retraction_status") != "aucune_alerte":
        return False
    types = filters.get("doc_types")
    if types is not None and document["doc_type"] not in types:
        return False
    published_from = filters.get("published_from")
    if published_from is not None:
        if date.fromisoformat(document["published_on"]) < date.fromisoformat(str(published_from)):
            return False
    max_tier = filters.get("max_tier")
    if max_tier is not None and document["tier"] > max_tier:
        return False
    if languages is not None and passage.get("language") not in languages:
        return False
    return True


def _passage_hit(passage: dict, document: dict, matched: int, total: int) -> dict:
    return {
        "document_id": document["document_id"],
        "version_id": passage["version_id"],
        "passage_id": passage["passage_id"],
        "excerpt": passage["text"],
        "span": {
            "section": passage.get("section_path"),
            "page_from": passage.get("page_from"),
            "page_to": passage.get("page_to"),
        },
        "scores": {"fts_matched": matched, "fts_tokens": total},
        "document": _card(document),
        "relations": [],
    }


def _table_hit(table: dict, document: dict, tokens: Sequence[str], matched: int, total: int) -> dict:
    excerpt = next((cell for cell in _table_cells(table) if _fold(cell) in {_fold(tok) for tok in tokens} or any(tok in _fold(cell) for tok in tokens)), "")
    return {
        "document_id": document["document_id"],
        "version_id": table["version_id"],
        "table_id": table["table_id"],
        "excerpt": excerpt,
        "span": {"caption": table.get("caption"), "page": table.get("page")},
        "scores": {"fts_matched": matched, "fts_tokens": total},
        "document": _card(document),
        "relations": [],
    }


def _metadata_hit(document: dict, matched: int, total: int) -> dict:
    return {
        "document_id": document["document_id"],
        "version_id": document["current_version_id"],
        "excerpt": document["title"],
        "span": {},
        "scores": {"fts_matched": matched, "fts_tokens": total},
        "document": _card(document),
        "relations": [],
    }


def _card(document: dict) -> dict:
    return {
        "title": document["title"],
        "published_on": document["published_on"],
        "doc_type": document["doc_type"],
        "tier": document["tier"],
        "tier_label": f"T{document['tier']}",
        "license_class": document["license_class"],
        "retraction_status": document["retraction_status"],
        "peer_reviewed": document.get("peer_reviewed"),
        "corroboration_required": document["tier"] == 5,
    }


def _table_cells(table: dict) -> Iterable[str]:
    for row in table["rows"]:
        for cell in row:
            yield str(cell)


def _tokens(text: str) -> List[str]:
    folded = _fold(text)
    found = []
    for token in _TOKEN.findall(folded):
        if len(token) >= 4 or any(char.isdigit() for char in token):
            found.append(token)
    return found


def _fold(text: str) -> str:
    nfkd = unicodedata.normalize("NFD", text.casefold())
    return "".join(ch for ch in nfkd if unicodedata.category(ch) != "Mn")
