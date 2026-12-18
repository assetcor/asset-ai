"""Mesures de recherche. Les chiffres viennent du code, pas d'un texte."""

from __future__ import annotations

from collections import Counter
from datetime import date
from decimal import Decimal
from typing import Dict, Mapping, Sequence

from asset_ia.akb.library.gold import THEMES
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.search import search
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.contracts import validate
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.values import reject_floats

_FILTERS = {"verification_status": ["importe_non_verifie"], "exclude_retracted": True}


def seed_gold(library: ResearchLibrary, gold: Mapping, *, render) -> Dict[str, str]:
    keyed: Dict[str, str] = {}
    for item in gold["documents"]:
        stored = ingest_native_pdf(
            library,
            pdf_bytes=render(item["body"]),
            actor="source_adapter",
            source_id="crossref",
            title=item["title"],
            language=item["language"],
            published_on=date.fromisoformat(item["published_on"]),
            version_published_on=date.fromisoformat(item["published_on"]),
            license_class="libre",
            doc_type="article_revu",
            authors=["Fixture Gold"],
            peer_reviewed=True,
            domain_tags=[item["theme"]],
        )
        structure_version(library, stored["current_version_id"], actor="source_adapter")
        keyed[item["key"]] = stored["document_id"]
    return keyed


def recall_at_k(
    library: ResearchLibrary,
    questions: Sequence[dict],
    keyed: Mapping[str, str],
    *,
    k: int,
) -> dict:
    if k < 1:
        raise AssetError(INPUT_INVALID, "k obligatoire et entier positif")
    expected = 0
    found = 0
    for question in questions:
        validate("library_gold_question.v1.json", question)
        wanted = _expected_ids(question, keyed)
        expected += len(wanted)
        hits = search(
            library,
            {
                "text": question["text"],
                "filters": dict(_FILTERS),
                "mode": "fts",
                "k": k,
                "languages": [question["language"]],
            },
        )
        retrieved = {item["document_id"] for item in hits["results"]}
        found += len(wanted & retrieved)
    return _share("recall", found, expected)


def citation_accuracy(
    library: ResearchLibrary,
    questions: Sequence[dict],
    keyed: Mapping[str, str],
) -> dict:
    expected = 0
    found = 0
    for question in questions:
        validate("library_gold_question.v1.json", question)
        for key in question["expected_keys"]:
            document_id = keyed.get(key)
            if document_id is None:
                raise AssetError(PRECONDITION_FAILED, f"document attendu inconnu : {key}")
            stored = library.documents[document_id]
            passage_id = stored["passages"][0]
            expected += 1
            try:
                library.resolve_citation(passage_id, question["quote"])
            except AssetError:
                continue
            found += 1
    return _share("accuracy", found, expected)


def duplicate_rate(library: ResearchLibrary) -> dict:
    hashes = [version["content_hash"] for version in library.versions.values() if version.get("content_hash")]
    unique = len(set(hashes))
    payload = {
        "documents": len(library.documents),
        "hashed_versions": len(hashes),
        "duplicates": len(hashes) - unique,
    }
    reject_floats(payload, "duplicate_rate")
    return payload


def coverage(library: ResearchLibrary) -> dict:
    themes: Counter = Counter()
    languages: Counter = Counter()
    tiers: Counter = Counter()
    for document in library.documents.values():
        tags = document.get("domain_tags") or []
        if tags:
            themes[tags[0]] += 1
        else:
            themes["non_thematise"] += 1
        languages[document["language"]] += 1
        tiers[str(document["tier"])] += 1
    payload = {
        "by_theme": {theme: themes.get(theme, 0) for theme in sorted(THEMES)},
        "by_language": {"fr": languages.get("fr", 0), "en": languages.get("en", 0)},
        "by_tier": {str(tier): tiers.get(str(tier), 0) for tier in range(1, 6)},
        "gaps": {
            "theme": sorted(theme for theme in THEMES if themes.get(theme, 0) == 0),
            "language": sorted(lang for lang in ("fr", "en") if languages.get(lang, 0) == 0),
            "tier": sorted(str(tier) for tier in range(1, 6) if tiers.get(str(tier), 0) == 0),
        },
    }
    if "non_thematise" in themes:
        payload["by_theme"]["non_thematise"] = themes["non_thematise"]
    reject_floats(payload, "coverage")
    return payload


def _expected_ids(question: dict, keyed: Mapping[str, str]) -> set:
    wanted = set()
    for key in question["expected_keys"]:
        document_id = keyed.get(key)
        if document_id is None:
            raise AssetError(PRECONDITION_FAILED, f"document attendu inconnu : {key}")
        wanted.add(document_id)
    if not wanted:
        raise AssetError(INSUFFICIENT_DATA, "aucun document attendu")
    return wanted


def _share(label: str, found: int, expected: int) -> dict:
    if expected < 1:
        raise AssetError(INSUFFICIENT_DATA, "aucun cas à mesurer")
    payload = {
        "found": found,
        "expected": expected,
        label: format(Decimal(found) / Decimal(expected), "f"),
    }
    reject_floats(payload, label)
    return payload
