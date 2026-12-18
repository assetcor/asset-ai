"""Récupération Core Knowledge. FTS sur énoncés et alias. Pas de vecteur (V-LB-02)."""

from __future__ import annotations

import re
import unicodedata
from datetime import date, datetime
from typing import List, Optional, Sequence

from asset_ia.akb.knowledge.review import (
    _alias_rows,
    _anchor,
    _current_authors,
    _current_source_id,
    _access_conditions,
    _controls,
    _declared_cases,
    _declared_method,
    _divergence_rows,
    _cited_checklist,
    _collected_on,
    _content_hash,
    _text_hash,
    _bibliography,
    _extraction_confidence,
    _doc_type,
    _document_language,
    _passage_language,
    _document_version_label,
    _current_version_label,
    _current_published_on,
    _current_collected_on,
    _current_content_hash,
    _current_text_hash,
    _current_extraction_method,
    _current_extraction_confidence,
    _current_bibliography,
    _current_text_stored,
    _document_published_on,
    _document_collected_on,
    _external_ids,
    _extraction_method,
    _is_excerpt,
    _cited_passages,
    _current_passages,
    _passage_page,
    _passage_position,
    _peer_reviewed,
    _numbers_verified,
    _unverified_numerics,
    _tables,
    _current_tables,
    _embedding_stale,
    _embedding_model,
    _embedding_provider,
    _embedding_model_name,
    _embedding_registered_on,
    _embedding_inactive,
    _embedding_notes,
    _series_unit,
    _series_content_hash,
    _series_body_hash,
    _dataset_unit,
    _dataset_frequency,
    _dataset_currency,
    _dataset_series_ref,
    _dataset_source_id,
    _series_frequency,
    _series_reference,
    _series_currency,
    _series_retrieved_at,
    _implementation_status,
    _method_question,
    _method_exclusion,
    _method_family,
    _method_level,
    _method_usage,
    _method_limitations,
    _method_alternatives,
    _method_preconditions,
    _license_class,
    _organization,
    _abstract,
    _domain_tags,
    _packet,
    _relations as _packet_relations,
    _retraction_status,
    _source_gate,
    _source_name,
    _source_tier,
    _source_license,
    _source_kind,
    _access_method,
    _base_url,
    _auth_required,
    _terms_url,
    _terms_checked_on,
    _health_status,
    _last_success_at,
    _is_test_source,
    _verification_status,
    _source_update,
    _text_withheld,
    _version_text_stored,
    packet_digest,
)
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.knowledge.vocab import ITEM_TYPES, STATUSES
from asset_ia.contracts import validate
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.access import can_read

DEFAULT_STATUSES = ("validated", "contested")
HISTORY_STATUSES = frozenset({"deprecated", "rejected"})
UNVALIDATED = frozenset({"candidate", "under_review"})
MODES = frozenset({"fts", "hybrid", "vector"})
_TOKEN = re.compile(r"[a-z0-9]+(?:\.[a-z0-9]+)*")


def get_item(
    knowledge: CoreKnowledge,
    key: str,
    *,
    actor: str,
    version: Optional[str] = None,
    as_of: Optional[date] = None,
) -> dict:
    _require_reader(actor)
    item_id = _resolve_key(knowledge, key)
    item = knowledge.items[item_id]
    version_id = version or item["current_version_id"]
    record = knowledge.versions.get(version_id)
    if record is None or record["item_id"] != item_id:
        raise AssetError(PRECONDITION_FAILED, "version de fiche introuvable")
    card = _card(knowledge, item, record, as_of=as_of)
    validate("knowledge_item_view.v1.json", card)
    return card


def export_item(knowledge: CoreKnowledge, item: dict) -> dict:
    if item.get("item_type") == "comportemental_asset_play":
        raise AssetError(
            PRECONDITION_FAILED,
            "K12 ne quitte pas l'AKB en V1 (V-KN-08)",
        )
    key = item.get("canonical_key")
    if not key:
        raise AssetError(INPUT_INVALID, "clé absente pour export")
    return get_item(knowledge, key, actor="validation")


def search_items(
    knowledge: CoreKnowledge,
    *,
    text: str,
    actor: str,
    statuses: Optional[Sequence[str]] = None,
    types: Optional[Sequence[str]] = None,
    languages: Optional[Sequence[str]] = None,
    mode: str = "fts",
) -> dict:
    _require_reader(actor)
    if not isinstance(text, str) or not text.strip():
        raise AssetError(INPUT_INVALID, "texte de requête obligatoire")
    if mode not in MODES:
        raise AssetError(INPUT_INVALID, "mode de recherche inconnu")
    if mode == "vector":
        raise AssetError(
            PRECONDITION_FAILED,
            "index vectoriel non disponible (V-LB-02)",
        )
    allowed = _statuses(statuses)
    type_filter = _types(types)
    items = list(knowledge.items.values())
    alias_hits = _alias_hits(knowledge, text, allowed, type_filter)
    if len(alias_hits) > 1:
        keys = " | ".join(sorted(alias_hits))
        raise AssetError(
            AMBIGUOUS_INPUT,
            "homonymie : préciser la clé",
            alternative=keys,
        )
    ranked: List[dict] = []
    if len(alias_hits) == 1:
        item = knowledge.items[alias_hits[0]]
        ranked.append(_card(knowledge, item, knowledge.versions[item["current_version_id"]]))
    else:
        tokens = _tokens(text)
        if not tokens:
            raise AssetError(INPUT_INVALID, "requête sans terme indexable")
        for item in items:
            if item["status"] not in allowed:
                continue
            if type_filter is not None and item["item_type"] not in type_filter:
                continue
            version = knowledge.versions[item["current_version_id"]]
            haystack = _haystack(item, version, languages)
            matched = sum(1 for token in tokens if token in haystack)
            if matched == len(tokens):
                ranked.append(_card(knowledge, item, version))
        ranked.sort(key=lambda row: row["canonical_key"])
    warnings = ["index vectoriel non branché (V-LB-02)"]
    if mode == "hybrid":
        warnings.append("mode hybride sans vecteur : FTS seulement")
    for row in ranked:
        warnings.extend(row["warnings"])
    payload = {"results": ranked, "warnings": _unique(warnings)}
    for row in payload["results"]:
        validate("knowledge_item_view.v1.json", row)
    validate("knowledge_search_result.v1.json", payload)
    return payload


def _require_reader(actor: str) -> None:
    if not can_read(actor, "knowledge"):
        raise AssetError(PRECONDITION_FAILED, "lecture knowledge non autorisée")


def _statuses(value: Optional[Sequence[str]]) -> tuple:
    if value is None:
        return DEFAULT_STATUSES
    if not isinstance(value, (list, tuple)) or not value:
        raise AssetError(INPUT_INVALID, "filtre de statut invalide")
    allowed = []
    for status in value:
        if status not in STATUSES:
            raise AssetError(INPUT_INVALID, "statut de recherche inconnu")
        allowed.append(status)
    return tuple(allowed)


def _types(value: Optional[Sequence[str]]):
    if value is None:
        return None
    if not isinstance(value, (list, tuple)) or not value:
        raise AssetError(INPUT_INVALID, "filtre de type invalide")
    for item_type in value:
        if item_type not in ITEM_TYPES:
            raise AssetError(INPUT_INVALID, "type de recherche inconnu")
    return frozenset(value)


def _resolve_key(knowledge: CoreKnowledge, key: str) -> str:
    label = key.strip()
    if not label:
        raise AssetError(INPUT_INVALID, "clé obligatoire")
    if label in knowledge.items:
        return label
    hits = _alias_hits(knowledge, label, tuple(STATUSES), None)
    if len(hits) > 1:
        raise AssetError(
            AMBIGUOUS_INPUT,
            "homonymie : préciser la clé",
            alternative=" | ".join(sorted(hits)),
        )
    if len(hits) == 1:
        return hits[0]
    raise AssetError(INPUT_INVALID, "fiche inconnue")


def _alias_hits(
    knowledge: CoreKnowledge,
    text: str,
    allowed: Sequence[str],
    type_filter,
) -> List[str]:
    needle = _fold(text.strip())
    found = []
    for item in knowledge.items.values():
        if item["status"] not in allowed:
            continue
        if type_filter is not None and item["item_type"] not in type_filter:
            continue
        if any(_fold(row["alias"]) == needle for rows in item["aliases"].values() for row in rows):
            found.append(item["canonical_key"])
    return found


def _card(knowledge: CoreKnowledge, item: dict, version: dict, as_of: Optional[date] = None) -> dict:
    warnings = []
    status = item["status"]
    if status in UNVALIDATED:
        warnings.append("non validée")
    if status == "contested":
        warnings.append("fiche contestée ; divergences à lire")
    if item.get("source_updated"):
        warnings.append("version de source plus récente ; comparaison à faire")
    if status in HISTORY_STATUSES:
        replacement = item.get("replacement") or item.get("contest_reason") or item.get("deprecation_reason")
        warnings.append("fiche hors usage courant")
        if replacement:
            warnings.append(str(replacement))
    if _expired(version.get("expires_on"), as_of):
        warnings.append("expirée à la date de référence")
    revalidation_alerts = knowledge.open_revalidation_alerts(item["item_id"])
    if revalidation_alerts:
        warnings.append("alerte de revalidation ouverte")
    evidence = [
        {
            "evidence_id": row["evidence_id"],
            "evidence_kind": row["evidence_kind"],
            "target_id": row["target_id"],
            "target_version": row["target_version"],
            "role": row["role"],
            "source_id": row.get("source_id"),
            "authors": list(row.get("authors") or []),
            "published_on": _evidence_published_on(knowledge, row),
            "tier": _evidence_tier(knowledge, row),
            "anchor": _anchor(knowledge, row, _evidence_document(knowledge, row)),
        }
        for row in knowledge.evidence.values()
        if row["version_id"] == version["version_id"]
    ]
    for reduced, source in zip(
        evidence,
        [row for row in knowledge.evidence.values() if row["version_id"] == version["version_id"]],
    ):
        document_published_on = _document_published_on(knowledge, source)
        if document_published_on:
            reduced["document_published_on"] = document_published_on
        current_authors = _current_authors(knowledge, source)
        if current_authors:
            reduced["current_authors"] = current_authors
        current_source = _current_source_id(knowledge, source)
        if current_source:
            reduced["current_source_id"] = current_source
        document_collected_on = _document_collected_on(knowledge, source)
        if document_collected_on:
            reduced["document_collected_on"] = document_collected_on
        source_name = _source_name(knowledge, source)
        if source_name:
            reduced["source_name"] = source_name
        provider_kind = _source_kind(knowledge, source)
        if provider_kind:
            reduced["provider_kind"] = provider_kind
        access_method = _access_method(knowledge, source)
        if access_method:
            reduced["access_method"] = access_method
        base_url = _base_url(knowledge, source)
        if base_url:
            reduced["base_url"] = base_url
        if _auth_required(knowledge, source):
            reduced["auth_required"] = True
        terms_url = _terms_url(knowledge, source)
        if terms_url:
            reduced["terms_url"] = terms_url
        terms_checked_on = _terms_checked_on(knowledge, source)
        if terms_checked_on:
            reduced["terms_checked_on"] = terms_checked_on
        health_status = _health_status(knowledge, source)
        if health_status:
            reduced["health_status"] = health_status
        last_success_at = _last_success_at(knowledge, source)
        if last_success_at:
            reduced["last_success_at"] = last_success_at
        if _is_test_source(knowledge, source):
            reduced["is_test"] = True
        note = source.get("note")
        if isinstance(note, str) and note.strip():
            reduced["note"] = note.strip()
        alert = _retraction_status(_evidence_document(knowledge, source))
        if alert:
            reduced["retraction_status"] = alert
        verification = _verification_status(_evidence_document(knowledge, source))
        if verification:
            reduced["verification_status"] = verification
        license_class = _license_class(_evidence_document(knowledge, source)) or _source_license(
            knowledge, source
        )
        if license_class:
            reduced["license_class"] = license_class
        if _text_withheld(_evidence_document(knowledge, source)):
            reduced["text_stored"] = False
        version_text_stored = _version_text_stored(knowledge, source)
        if version_text_stored is True or version_text_stored is False:
            reduced["version_text_stored"] = version_text_stored
        organization = _organization(_evidence_document(knowledge, source))
        if organization:
            reduced["organization"] = organization
        abstract = _abstract(_evidence_document(knowledge, source))
        if abstract:
            reduced["abstract"] = abstract
        domain_tags = _domain_tags(_evidence_document(knowledge, source))
        if domain_tags:
            reduced["domain_tags"] = domain_tags
        doc_type = _doc_type(_evidence_document(knowledge, source))
        if doc_type:
            reduced["doc_type"] = doc_type
        language = _document_language(_evidence_document(knowledge, source))
        if language:
            reduced["language"] = language
        passage_language = _passage_language(knowledge, source)
        if passage_language:
            reduced["passage_language"] = passage_language
        document_version = _document_version_label(knowledge, source)
        if document_version:
            reduced["document_version"] = document_version
        current_version = _current_version_label(knowledge, source)
        if current_version:
            reduced["current_version_label"] = current_version
        current_published_on = _current_published_on(knowledge, source)
        if current_published_on:
            reduced["current_published_on"] = current_published_on
        current_collected_on = _current_collected_on(knowledge, source)
        if current_collected_on:
            reduced["current_collected_on"] = current_collected_on
        current_content_hash = _current_content_hash(knowledge, source)
        if current_content_hash:
            reduced["current_content_hash"] = current_content_hash
        current_text_hash = _current_text_hash(knowledge, source)
        if current_text_hash:
            reduced["current_text_hash"] = current_text_hash
        current_extraction_method = _current_extraction_method(knowledge, source)
        if current_extraction_method:
            reduced["current_extraction_method"] = current_extraction_method
        current_extraction_confidence = _current_extraction_confidence(knowledge, source)
        if current_extraction_confidence:
            reduced["current_extraction_confidence"] = current_extraction_confidence
        current_references = _current_bibliography(knowledge, source)
        if current_references:
            reduced["current_references"] = current_references
        current_text_stored = _current_text_stored(knowledge, source)
        if current_text_stored is True or current_text_stored is False:
            reduced["current_text_stored"] = current_text_stored
        page = _passage_page(knowledge, source)
        if page:
            reduced["page"] = page
        if _is_excerpt(knowledge, source):
            reduced["is_excerpt"] = True
        passages = _cited_passages(knowledge, source)
        if passages:
            reduced["passages"] = passages
        current_passages = _current_passages(knowledge, source)
        if current_passages:
            reduced["current_passages"] = current_passages
        external_ids = _external_ids(_evidence_document(knowledge, source))
        if external_ids:
            reduced["external_ids"] = external_ids
        collected_on = _collected_on(knowledge, source)
        if collected_on:
            reduced["collected_on"] = collected_on
        access_conditions = _access_conditions(_evidence_document(knowledge, source))
        if access_conditions:
            reduced["access_conditions"] = access_conditions
        extraction_method = _extraction_method(knowledge, source)
        if extraction_method:
            reduced["extraction_method"] = extraction_method
        content_hash = _content_hash(knowledge, source)
        if content_hash:
            reduced["content_hash"] = content_hash
        text_hash = _text_hash(knowledge, source)
        if text_hash:
            reduced["text_hash"] = text_hash
        references = _bibliography(knowledge, source)
        if references:
            reduced["references"] = references
        confidence = _extraction_confidence(knowledge, source)
        if confidence:
            reduced["extraction_confidence"] = confidence
        position = _passage_position(knowledge, source)
        if position:
            reduced["position"] = position
        if _peer_reviewed(_evidence_document(knowledge, source)):
            reduced["peer_reviewed"] = True
        if _numbers_verified(knowledge, source):
            reduced["numeric_verified"] = True
        unverified = _unverified_numerics(knowledge, source)
        if unverified:
            reduced["unverified_numerics"] = unverified
        tables = _tables(knowledge, source)
        if tables:
            reduced["tables"] = tables
        current_tables = _current_tables(knowledge, source)
        if current_tables:
            reduced["current_tables"] = current_tables
        if _embedding_stale(knowledge, source):
            reduced["embedding_stale"] = True
        embedding_model = _embedding_model(knowledge, source)
        if embedding_model:
            reduced["embedding_model"] = embedding_model
        embedding_provider = _embedding_provider(knowledge, source)
        if embedding_provider:
            reduced["embedding_provider"] = embedding_provider
        embedding_model_name = _embedding_model_name(knowledge, source)
        if embedding_model_name:
            reduced["embedding_model_name"] = embedding_model_name
        embedding_registered_on = _embedding_registered_on(knowledge, source)
        if embedding_registered_on:
            reduced["embedding_registered_on"] = embedding_registered_on
        if _embedding_inactive(knowledge, source):
            reduced["embedding_inactive"] = True
        embedding_notes = _embedding_notes(knowledge, source)
        if embedding_notes:
            reduced["embedding_notes"] = embedding_notes
        unit = _series_unit(knowledge, source)
        if unit:
            reduced["unit"] = unit
        series_hash = _series_content_hash(knowledge, source)
        if series_hash:
            reduced["series_content_hash"] = series_hash
        series_body = _series_body_hash(knowledge, source)
        if series_body:
            reduced["series_body_hash"] = series_body
        dataset_unit = _dataset_unit(knowledge, source)
        if dataset_unit:
            reduced["dataset_unit"] = dataset_unit
        dataset_frequency = _dataset_frequency(knowledge, source)
        if dataset_frequency:
            reduced["dataset_frequency"] = dataset_frequency
        dataset_currency = _dataset_currency(knowledge, source)
        if dataset_currency:
            reduced["dataset_currency"] = dataset_currency
        dataset_series_ref = _dataset_series_ref(knowledge, source)
        if dataset_series_ref:
            reduced["dataset_series_ref"] = dataset_series_ref
        dataset_source_id = _dataset_source_id(knowledge, source)
        if dataset_source_id:
            reduced["dataset_source_id"] = dataset_source_id
        frequency = _series_frequency(knowledge, source)
        if frequency:
            reduced["frequency"] = frequency
        series_ref = _series_reference(knowledge, source)
        if series_ref:
            reduced["series_ref"] = series_ref
        currency = _series_currency(knowledge, source)
        if currency:
            reduced["currency"] = currency
        retrieved_at = _series_retrieved_at(knowledge, source)
        if retrieved_at:
            reduced["retrieved_at"] = retrieved_at
        implementation_status = _implementation_status(source)
        if implementation_status:
            reduced["implementation_status"] = implementation_status
        question = _method_question(source)
        if question:
            reduced["question"] = question
        exclusion = _method_exclusion(source)
        if exclusion:
            reduced["when_not_to_use"] = exclusion
        family = _method_family(source)
        if family:
            reduced["family"] = family
        method_level = _method_level(source)
        if method_level:
            reduced["method_level"] = method_level
        usage = _method_usage(source)
        if usage:
            reduced["when_to_use"] = usage
        limitations = _method_limitations(source)
        if limitations:
            reduced["limitations"] = limitations
        alternatives = _method_alternatives(source)
        if alternatives:
            reduced["alternatives"] = alternatives
        preconditions = _method_preconditions(source)
        if preconditions:
            reduced["preconditions"] = preconditions
    shown = _packet(knowledge, item["item_id"])
    card = {
        "canonical_key": item["canonical_key"],
        "item_id": item["item_id"],
        "status": status,
        "item_type": item["item_type"],
        "nature": item["nature"],
        "validation_level": item["validation_level"],
        "proposer": version["created_by"],
        "reviewer": item.get("reviewer"),
        "version_id": version["version_id"],
        "version_label": version["version_label"],
        "title_fr": version["title_fr"],
        "title_en": version["title_en"],
        "canonical_language": version.get("canonical_language"),
        "created_at": version.get("created_at"),
        "statement": version["statement"],
        "limits": version.get("limits"),
        "scope": version.get("scope") or {},
        "last_verified_on": version.get("last_verified_on"),
        "expires_on": version.get("expires_on"),
        "declared_cases": _declared_cases(version),
        "aliases": _alias_rows(item.get("aliases") or {}),
        "controls": _controls(version),
        "source_gate": _source_gate(knowledge, item, evidence),
        "packet_digest": packet_digest(shown),
        "checklist": dict(shown["checklist"]),
        "evidence": evidence,
        "relations": _packet_relations(knowledge, item["canonical_key"]),
        "divergences": _divergence_rows(item.get("divergences")),
        "warnings": warnings,
    }
    if revalidation_alerts:
        card["revalidation_alerts"] = revalidation_alerts
    binding = _declared_method(version)
    if binding:
        card["declared_method"] = binding
    reason = version.get("change_reason")
    if isinstance(reason, str) and reason.strip():
        card["change_reason"] = reason.strip()
    if "impact" in version:
        card["impact"] = sorted(str(key) for key in (version.get("impact") or []))
    stored_note = item.get("review_note")
    if isinstance(stored_note, str) and stored_note.strip():
        card["review_note"] = stored_note.strip()
    uncertainty = version.get("uncertainties")
    if isinstance(uncertainty, str) and uncertainty.strip():
        card["uncertainties"] = uncertainty.strip()
    if version.get("translation_stale") is True:
        card["translation_stale"] = True
    if version.get("title_en_is_translation") is False:
        card["title_en_is_translation"] = False
    source_update = _source_update(item.get("source_updated"))
    if source_update:
        card["source_updated"] = source_update
    for key in ("contest_reason", "deprecation_reason", "replacement"):
        text = item.get(key)
        if isinstance(text, str) and text.strip():
            card[key] = text.strip()
    review = knowledge.reviews.get(item.get("current_review_id") or "")
    note = None if review is None else review.get("dissent")
    if note:
        card["dissent"] = note
    when = None if review is None else review.get("decided_at")
    if isinstance(when, str) and when.strip():
        card["decided_at"] = when.strip()
    chosen = None if review is None else review.get("decision")
    if isinstance(chosen, str) and chosen.strip():
        card["decision"] = chosen.strip()
    cited = None if review is None else review.get("packet_hash")
    if cited:
        card["cited_digest"] = cited
        frozen = dict(_packet(knowledge, item["item_id"]))
        frozen["status"] = review.get("cited_status") or "under_review"
        decision = review.get("decision")
        if decision == "valider":
            frozen.pop("last_verified_on", None)
        if decision in {"valider", "rejeter", "complements"}:
            frozen.pop("dissent", None)
            frozen["checklist"] = _cited_checklist(review)
        if decision == "contester":
            frozen.pop("contest_reason", None)
        if decision == "deprecier":
            frozen.pop("deprecation_reason", None)
            frozen.pop("replacement", None)
        _rewind_decided_at(frozen, review)
        _rewind_decision(frozen, review)
        if cited != packet_digest(frozen):
            card["warnings"].append("empreinte citée différente du paquet courant")
    return card


def _evidence_document(knowledge: CoreKnowledge, row: dict):
    library = knowledge.library
    if library is None:
        return None
    if row["evidence_kind"] == "document":
        return library.documents.get(row["target_id"])
    if row["evidence_kind"] == "passage":
        passage = library.passages.get(row["target_id"])
        if passage is None:
            return None
        return library.documents.get(passage["document_id"])
    return None


def _evidence_tier(knowledge: CoreKnowledge, row: dict):
    document = _evidence_document(knowledge, row)
    tier = None if document is None else document.get("tier")
    if tier is None:
        tier = _source_tier(knowledge, row)
    return tier


def _evidence_published_on(knowledge: CoreKnowledge, row: dict):
    library = knowledge.library
    if library is None:
        return None
    version_id = None
    if row["evidence_kind"] == "document":
        version_id = row.get("target_version")
    elif row["evidence_kind"] == "passage":
        passage = library.passages.get(row["target_id"])
        version_id = None if passage is None else passage.get("version_id")
    if not version_id:
        return None
    version = library.versions.get(version_id)
    if version is None:
        return None
    return version.get("published_on")


def _haystack(item: dict, version: dict, languages: Optional[Sequence[str]]) -> str:
    parts = []
    langs = set(languages) if languages is not None else {"fr", "en"}
    if "fr" in langs:
        parts.extend([version["title_fr"], version["statement"], version.get("limits") or ""])
        parts.extend(row["alias"] for row in item["aliases"].get("fr", []))
    if "en" in langs:
        parts.append(version["title_en"])
        parts.extend(row["alias"] for row in item["aliases"].get("en", []))
    parts.append(item["canonical_key"])
    return _fold(" ".join(parts))


def _tokens(text: str) -> List[str]:
    folded = _fold(text)
    found = []
    for token in _TOKEN.findall(folded):
        if len(token) >= 4 or any(char.isdigit() for char in token):
            found.append(token)
    return found


def _rewind_decision(packet: dict, review) -> None:
    if not isinstance(review, dict) or "cited_decision" not in review:
        packet.pop("decision", None)
        return
    value = review.get("cited_decision")
    if isinstance(value, str) and value.strip():
        packet["decision"] = value.strip()
    else:
        packet.pop("decision", None)


def _rewind_decided_at(packet: dict, review) -> None:
    if not isinstance(review, dict) or "cited_decided_at" not in review:
        packet.pop("decided_at", None)
        return
    value = review.get("cited_decided_at")
    if isinstance(value, str) and value.strip():
        packet["decided_at"] = value.strip()
    else:
        packet.pop("decided_at", None)


def _expired(expires_on: Optional[str], as_of: Optional[date]) -> bool:
    if not expires_on or as_of is None:
        return False
    return date.fromisoformat(expires_on) <= as_of


def reference_date(value: object) -> date:
    if isinstance(value, date) and not isinstance(value, datetime):
        return value
    if isinstance(value, datetime):
        return value.date()
    if not isinstance(value, str) or not value.strip():
        raise AssetError(INPUT_INVALID, "date de référence obligatoire")
    text = value.strip().replace("Z", "+00:00")
    if "T" in text:
        return datetime.fromisoformat(text).date()
    return date.fromisoformat(text)


def _fold(text: str) -> str:
    nfkd = unicodedata.normalize("NFD", text.casefold())
    return "".join(ch for ch in nfkd if unicodedata.category(ch) != "Mn")


def _unique(values: Sequence[str]) -> List[str]:
    seen = []
    for item in values:
        if item not in seen:
            seen.append(item)
    return seen
