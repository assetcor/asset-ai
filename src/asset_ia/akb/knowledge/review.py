"""Écran minimal de revue. ADR-0012. Donnée affichée, pas une instruction."""

from __future__ import annotations

import hashlib
from datetime import date, datetime, timezone
from decimal import Decimal
from html import escape
from typing import Optional

from asset_ia.akb.knowledge.store import SUPPORTING_ROLES, CoreKnowledge
from asset_ia.akb.knowledge.vocab import (
    CHECKLIST_KEYS,
    CHECKLIST_LABELS,
    DEPENDENCY_RELATIONS,
    LEVEL_PRIORITY,
)
from asset_ia.clock import format_paris
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.governance.access import can_read
from asset_ia.governance.hashing import fingerprint

QUEUE_STATUSES = ("under_review", "candidate")
_SCREEN_DIGIT = "un chiffre est entré dans l'écran de revue"


def review_queue(knowledge: CoreKnowledge, *, actor: str) -> list:
    _require_reviewer(actor)
    rows = []
    for item in knowledge.items.values():
        if item["status"] not in QUEUE_STATUSES:
            continue
        level = item["validation_level"]
        rows.append(
            {
                "item_id": item["item_id"],
                "canonical_key": item["canonical_key"],
                "status": item["status"],
                "validation_level": level,
                "priority": LEVEL_PRIORITY[level],
                "title_fr": knowledge.versions[item["current_version_id"]]["title_fr"],
            }
        )
    ordered = []
    for status in QUEUE_STATUSES:
        ordered.extend(
            _dependency_order(knowledge, [row for row in rows if row["status"] == status])
        )
    return ordered


def _dependency_order(knowledge: CoreKnowledge, rows: list) -> list:
    by_key = {row["canonical_key"]: row for row in rows}
    keys = set(by_key)
    followers = {key: set() for key in keys}
    pending = {key: 0 for key in keys}
    for relation in knowledge.relations.values():
        if relation["relation"] not in DEPENDENCY_RELATIONS:
            continue
        needed = relation["to_item"]
        user = relation["from_item"]
        if needed in keys and user in keys and needed != user and user not in followers[needed]:
            followers[needed].add(user)
            pending[user] += 1
    ready = [key for key in keys if pending[key] == 0]
    ordered = []
    while ready:
        ready.sort(key=lambda key: (by_key[key]["priority"], key))
        key = ready.pop(0)
        ordered.append(by_key[key])
        for nxt in followers[key]:
            pending[nxt] -= 1
            if pending[nxt] == 0:
                ready.append(nxt)
    if len(ordered) != len(rows):
        raise AssetError(PRECONDITION_FAILED, "cycle dans la file de revue")
    return ordered


def review_packet(knowledge: CoreKnowledge, item_id: str, *, actor: str) -> dict:
    _require_reviewer(actor)
    return _packet(knowledge, item_id)


def _packet(knowledge: CoreKnowledge, item_id: str) -> dict:
    item = knowledge.items.get(item_id)
    if item is None:
        raise AssetError(PRECONDITION_FAILED, "fiche inconnue")
    version = knowledge.versions[item["current_version_id"]]
    evidence = [
        _shown_evidence(knowledge, row)
        for row in knowledge.evidence.values()
        if row["version_id"] == item["current_version_id"]
    ]
    relations = _relations(knowledge, item["item_id"])
    source_gate = _source_gate(knowledge, item, evidence)
    payload = {
        "item_id": item["item_id"],
        "canonical_key": item["canonical_key"],
        "version_label": version["version_label"],
        "status": item["status"],
        "item_type": item["item_type"],
        "nature": item["nature"],
        "validation_level": item["validation_level"],
        "priority": LEVEL_PRIORITY[item["validation_level"]],
        "title_fr": version["title_fr"],
        "title_en": version["title_en"],
        "canonical_language": version.get("canonical_language"),
        "created_at": version.get("created_at"),
        "statement": version["statement"],
        "change_reason": _present_text(version.get("change_reason")),
        "limits": version.get("limits"),
        "scope": _present_scope(version.get("scope")),
        "expires_on": version.get("expires_on"),
        "last_verified_on": version.get("last_verified_on"),
        "declared_cases": _declared_cases(version),
        "controls": _controls(version),
        "proposer": version["created_by"],
        "reviewer": item.get("reviewer"),
        "evidence": evidence,
        "relations": relations,
        "aliases": _alias_rows(item.get("aliases") or {}),
        "source_gate": source_gate,
        "checklist": _stored_checklist(knowledge, item),
    }
    if "impact" in version:
        payload["impact"] = sorted(str(key) for key in (version.get("impact") or []))
    uncertainty = _present_text(version.get("uncertainties"))
    if uncertainty:
        payload["uncertainties"] = uncertainty
    divergences = _divergence_rows(item.get("divergences"))
    if divergences:
        payload["divergences"] = divergences
    if version.get("translation_stale") is True:
        payload["translation_stale"] = True
    if version.get("title_en_is_translation") is False:
        payload["title_en_is_translation"] = False
    source_update = _source_update(item.get("source_updated"))
    if source_update:
        payload["source_updated"] = source_update
    for key in ("contest_reason", "deprecation_reason", "replacement"):
        text = _present_text(item.get(key))
        if text:
            payload[key] = text
    note = item.get("review_note")
    if isinstance(note, str) and note.strip():
        payload["review_note"] = note.strip()
    dissent = _stored_dissent(knowledge, item)
    if dissent:
        payload["dissent"] = dissent
    decided_at = _stored_decided_at(knowledge, item)
    if decided_at:
        payload["decided_at"] = decided_at
    decision = _stored_decision(knowledge, item)
    if decision:
        payload["decision"] = decision
    declared_method = _declared_method(version)
    if declared_method:
        payload["declared_method"] = declared_method
    return payload


def packet_digest(packet: dict) -> str:
    evidence = []
    for row in packet.get("evidence") or []:
        reduced = {
            "evidence_kind": row.get("evidence_kind"),
            "role": row.get("role"),
            "source_id": row.get("source_id"),
            "authors": list(row.get("authors") or []),
            "published_on": row.get("published_on"),
            "tier": row.get("tier"),
            "anchor": row.get("anchor"),
        }
        current_authors = row.get("current_authors")
        if isinstance(current_authors, list) and current_authors:
            reduced["current_authors"] = list(current_authors)
        current_source = _present_text(row.get("current_source_id"))
        if current_source:
            reduced["current_source_id"] = current_source
        source_name = _present_text(row.get("source_name"))
        if source_name:
            reduced["source_name"] = source_name
        provider_kind = _present_text(row.get("provider_kind"))
        if provider_kind:
            reduced["provider_kind"] = provider_kind
        access_method = _present_text(row.get("access_method"))
        if access_method:
            reduced["access_method"] = access_method
        base_url = _present_text(row.get("base_url"))
        if base_url:
            reduced["base_url"] = base_url
        if row.get("auth_required") is True:
            reduced["auth_required"] = True
        terms_url = _present_text(row.get("terms_url"))
        if terms_url:
            reduced["terms_url"] = terms_url
        terms_checked_on = _present_text(row.get("terms_checked_on"))
        if terms_checked_on:
            reduced["terms_checked_on"] = terms_checked_on
        document_published_on = _present_text(row.get("document_published_on"))
        if document_published_on:
            reduced["document_published_on"] = document_published_on
        document_collected_on = _present_text(row.get("document_collected_on"))
        if document_collected_on:
            reduced["document_collected_on"] = document_collected_on
        health_status = _present_text(row.get("health_status"))
        if health_status:
            reduced["health_status"] = health_status
        last_success_at = _present_text(row.get("last_success_at"))
        if last_success_at:
            reduced["last_success_at"] = last_success_at
        if row.get("is_test") is True:
            reduced["is_test"] = True
        note = _present_text(row.get("note"))
        if note:
            reduced["note"] = note
        alert = _present_text(row.get("retraction_status"))
        if alert and alert != "aucune_alerte":
            reduced["retraction_status"] = alert
        verification = _present_text(row.get("verification_status"))
        if verification and verification != "importe_non_verifie":
            reduced["verification_status"] = verification
        license_class = _present_text(row.get("license_class"))
        if license_class and license_class != "libre":
            reduced["license_class"] = license_class
        if row.get("text_stored") is False:
            reduced["text_stored"] = False
        if row.get("version_text_stored") is True:
            reduced["version_text_stored"] = True
        elif row.get("version_text_stored") is False:
            reduced["version_text_stored"] = False
        organization = _present_text(row.get("organization"))
        if organization:
            reduced["organization"] = organization
        abstract = _present_text(row.get("abstract"))
        if abstract:
            reduced["abstract"] = abstract
        domain_tags = row.get("domain_tags")
        if isinstance(domain_tags, list) and domain_tags:
            reduced["domain_tags"] = list(domain_tags)
        doc_type = _present_text(row.get("doc_type"))
        if doc_type:
            reduced["doc_type"] = doc_type
        language = _present_text(row.get("language"))
        if language:
            reduced["language"] = language
        passage_language = _present_text(row.get("passage_language"))
        if passage_language:
            reduced["passage_language"] = passage_language
        document_version = _present_text(row.get("document_version"))
        if document_version:
            reduced["document_version"] = document_version
        current_version = _present_text(row.get("current_version_label"))
        if current_version:
            reduced["current_version_label"] = current_version
        current_published_on = _present_text(row.get("current_published_on"))
        if current_published_on:
            reduced["current_published_on"] = current_published_on
        current_collected_on = _present_text(row.get("current_collected_on"))
        if current_collected_on:
            reduced["current_collected_on"] = current_collected_on
        current_content_hash = _present_text(row.get("current_content_hash"))
        if current_content_hash:
            reduced["current_content_hash"] = current_content_hash
        current_text_hash = _present_text(row.get("current_text_hash"))
        if current_text_hash:
            reduced["current_text_hash"] = current_text_hash
        current_extraction_method = _present_text(row.get("current_extraction_method"))
        if current_extraction_method:
            reduced["current_extraction_method"] = current_extraction_method
        current_extraction_confidence = _present_text(row.get("current_extraction_confidence"))
        if current_extraction_confidence:
            reduced["current_extraction_confidence"] = current_extraction_confidence
        current_references = row.get("current_references")
        if isinstance(current_references, list) and current_references:
            reduced["current_references"] = list(current_references)
        if row.get("current_text_stored") is True:
            reduced["current_text_stored"] = True
        elif row.get("current_text_stored") is False:
            reduced["current_text_stored"] = False
        page = _present_text(row.get("page"))
        if page:
            reduced["page"] = page
        if row.get("is_excerpt") is True:
            reduced["is_excerpt"] = True
        passages = row.get("passages")
        if isinstance(passages, list) and passages:
            reduced["passages"] = list(passages)
        current_passages = row.get("current_passages")
        if isinstance(current_passages, list) and current_passages:
            reduced["current_passages"] = list(current_passages)
        external_ids = row.get("external_ids")
        if isinstance(external_ids, dict) and external_ids:
            reduced["external_ids"] = {
                str(key): external_ids[key] for key in sorted(external_ids)
            }
        collected_on = _present_text(row.get("collected_on"))
        if collected_on:
            reduced["collected_on"] = collected_on
        access_conditions = _present_text(row.get("access_conditions"))
        if access_conditions:
            reduced["access_conditions"] = access_conditions
        extraction_method = _present_text(row.get("extraction_method"))
        if extraction_method:
            reduced["extraction_method"] = extraction_method
        content_hash = _present_text(row.get("content_hash"))
        if content_hash:
            reduced["content_hash"] = content_hash
        text_hash = _present_text(row.get("text_hash"))
        if text_hash:
            reduced["text_hash"] = text_hash
        references = row.get("references")
        if isinstance(references, list) and references:
            reduced["references"] = list(references)
        confidence = _present_text(row.get("extraction_confidence"))
        if confidence:
            reduced["extraction_confidence"] = confidence
        position = _present_text(row.get("position"))
        if position:
            reduced["position"] = position
        if row.get("peer_reviewed") is True:
            reduced["peer_reviewed"] = True
        if row.get("numeric_verified") is True:
            reduced["numeric_verified"] = True
        unverified = row.get("unverified_numerics")
        if isinstance(unverified, list) and unverified:
            reduced["unverified_numerics"] = list(unverified)
        tables = row.get("tables")
        if isinstance(tables, list) and tables:
            reduced["tables"] = list(tables)
        current_tables = row.get("current_tables")
        if isinstance(current_tables, list) and current_tables:
            reduced["current_tables"] = list(current_tables)
        if row.get("embedding_stale") is True:
            reduced["embedding_stale"] = True
        embedding_model = _present_text(row.get("embedding_model"))
        if embedding_model:
            reduced["embedding_model"] = embedding_model
        embedding_provider = _present_text(row.get("embedding_provider"))
        if embedding_provider:
            reduced["embedding_provider"] = embedding_provider
        embedding_model_name = _present_text(row.get("embedding_model_name"))
        if embedding_model_name:
            reduced["embedding_model_name"] = embedding_model_name
        embedding_registered_on = _present_text(row.get("embedding_registered_on"))
        if embedding_registered_on:
            reduced["embedding_registered_on"] = embedding_registered_on
        if row.get("embedding_inactive") is True:
            reduced["embedding_inactive"] = True
        embedding_notes = _present_text(row.get("embedding_notes"))
        if embedding_notes:
            reduced["embedding_notes"] = embedding_notes
        unit = _present_text(row.get("unit"))
        if unit:
            reduced["unit"] = unit
        series_hash = _present_text(row.get("series_content_hash"))
        if series_hash:
            reduced["series_content_hash"] = series_hash
        series_body = _present_text(row.get("series_body_hash"))
        if series_body:
            reduced["series_body_hash"] = series_body
        dataset_unit = _present_text(row.get("dataset_unit"))
        if dataset_unit:
            reduced["dataset_unit"] = dataset_unit
        dataset_frequency = _present_text(row.get("dataset_frequency"))
        if dataset_frequency:
            reduced["dataset_frequency"] = dataset_frequency
        dataset_currency = _present_text(row.get("dataset_currency"))
        if dataset_currency:
            reduced["dataset_currency"] = dataset_currency
        dataset_series_ref = _present_text(row.get("dataset_series_ref"))
        if dataset_series_ref:
            reduced["dataset_series_ref"] = dataset_series_ref
        dataset_source_id = _present_text(row.get("dataset_source_id"))
        if dataset_source_id:
            reduced["dataset_source_id"] = dataset_source_id
        frequency = _present_text(row.get("frequency"))
        if frequency:
            reduced["frequency"] = frequency
        series_ref = _present_text(row.get("series_ref"))
        if series_ref:
            reduced["series_ref"] = series_ref
        currency = _present_text(row.get("currency"))
        if currency:
            reduced["currency"] = currency
        retrieved_at = _present_text(row.get("retrieved_at"))
        if retrieved_at:
            reduced["retrieved_at"] = retrieved_at
        implementation_status = _present_text(row.get("implementation_status"))
        if implementation_status:
            reduced["implementation_status"] = implementation_status
        question = _present_text(row.get("question"))
        if question:
            reduced["question"] = question
        exclusion = _present_text(row.get("when_not_to_use"))
        if exclusion:
            reduced["when_not_to_use"] = exclusion
        family = _present_text(row.get("family"))
        if family:
            reduced["family"] = family
        method_level = _present_text(row.get("method_level"))
        if method_level:
            reduced["method_level"] = method_level
        usage = _present_text(row.get("when_to_use"))
        if usage:
            reduced["when_to_use"] = usage
        limitations = row.get("limitations")
        if isinstance(limitations, list) and limitations:
            reduced["limitations"] = list(limitations)
        alternatives = row.get("alternatives")
        if isinstance(alternatives, list) and alternatives:
            reduced["alternatives"] = list(alternatives)
        preconditions = row.get("preconditions")
        if isinstance(preconditions, list) and preconditions:
            reduced["preconditions"] = list(preconditions)
        evidence.append(reduced)
    evidence.sort(key=lambda row: (str(row["role"]), str(row["evidence_kind"]), str(row["anchor"])))
    body = {
        "canonical_key": packet["canonical_key"],
        "version_label": packet.get("version_label"),
        "item_type": packet.get("item_type"),
        "nature": packet.get("nature"),
        "status": packet["status"],
        "validation_level": packet["validation_level"],
        "statement": packet["statement"],
        "title_fr": packet.get("title_fr"),
        "title_en": packet.get("title_en"),
        "canonical_language": packet.get("canonical_language"),
        "created_at": packet.get("created_at"),
        "limits": packet.get("limits"),
        "expires_on": packet.get("expires_on"),
        "source_gate": packet["source_gate"],
        "evidence": evidence,
        "relations": packet["relations"],
        "aliases": packet.get("aliases") or [],
        "proposer": packet.get("proposer"),
        "reviewer": packet.get("reviewer"),
        "declared_cases": list(packet.get("declared_cases") or []),
        "checklist": packet["checklist"],
    }
    scope = _present_scope(packet.get("scope"))
    if scope:
        body["scope"] = scope
    reason = _present_text(packet.get("change_reason"))
    if reason:
        body["change_reason"] = reason
    if "impact" in packet:
        body["impact"] = list(packet.get("impact") or [])
    uncertainty = _present_text(packet.get("uncertainties"))
    if uncertainty:
        body["uncertainties"] = uncertainty
    if packet.get("divergences"):
        body["divergences"] = packet["divergences"]
    if packet.get("translation_stale") is True:
        body["translation_stale"] = True
    if packet.get("title_en_is_translation") is False:
        body["title_en_is_translation"] = False
    verified = packet.get("last_verified_on")
    if isinstance(verified, str) and verified.strip():
        body["last_verified_on"] = verified.strip()
    if packet.get("source_updated"):
        body["source_updated"] = packet["source_updated"]
    for key in ("contest_reason", "deprecation_reason", "replacement"):
        text = _present_text(packet.get(key))
        if text:
            body[key] = text
    note = packet.get("review_note")
    if isinstance(note, str) and note.strip():
        body["review_note"] = note.strip()
    dissent = _present_text(packet.get("dissent"))
    if dissent:
        body["dissent"] = dissent
    decided_at = _present_text(packet.get("decided_at"))
    if decided_at:
        body["decided_at"] = decided_at
    decision = _present_text(packet.get("decision"))
    if decision:
        body["decision"] = decision
    if packet.get("controls"):
        body["controls"] = packet["controls"]
    declared_method = packet.get("declared_method")
    if isinstance(declared_method, dict) and declared_method:
        body["declared_method"] = declared_method
    return fingerprint(body)


def _revalidation_alert_lines(knowledge: CoreKnowledge, item_id: str) -> str:
    rows = knowledge.open_revalidation_alerts(item_id)
    if not rows:
        return ""
    items = []
    for row in rows:
        digest = row.get("packet_hash")
        hash_line = (
            f" — empreinte <code>{escape(str(digest))}</code>"
            if isinstance(digest, str) and digest
            else ""
        )
        items.append(f"<li>{escape(str(row['trigger']))}{hash_line}</li>")
    return f"<h3>File de revalidation</h3><ul>{''.join(items)}</ul>"


def decide_matching_packet(
    knowledge: CoreKnowledge,
    item_id: str,
    *,
    actor: str,
    decision: str,
    checklist: dict,
    packet_hash: str,
    dissent: Optional[str] = None,
) -> dict:
    if actor != "validation":
        raise AssetError(PRECONDITION_FAILED, "KC-10 : seul le relecteur humain statue")
    packet = review_packet(knowledge, item_id, actor=actor)
    if packet_hash != packet_digest(packet):
        raise AssetError(PRECONDITION_FAILED, "paquet de revue périmé")
    return knowledge.decide_review(
        item_id,
        actor=actor,
        decision=decision,
        checklist=checklist,
        dissent=dissent,
        packet_hash=packet_hash,
    )


def render_review_html(
    knowledge: CoreKnowledge,
    *,
    actor: str,
    notes=None,
    exclude_canonical_keys: frozenset[str] | None = None,
) -> str:
    queue = review_queue(knowledge, actor=actor)
    if exclude_canonical_keys:
        queue = [
            entry
            for entry in queue
            if entry["canonical_key"] not in exclude_canonical_keys
        ]
    rows = []
    for entry in queue:
        packet = review_packet(knowledge, entry["item_id"], actor=actor)
        supplied = (notes or {}).get(packet["item_id"])
        note = supplied if supplied is not None else packet.get("review_note")
        if note and any(character.isdigit() for character in str(note)):
            raise AssetError(PRECONDITION_FAILED, "un chiffre est entré dans l'écran de revue")
        shown = dict(packet)
        if isinstance(note, str) and note.strip():
            shown["review_note"] = note.strip()
        else:
            shown.pop("review_note", None)
        proofs = "".join(_proof_line(row) for row in packet["evidence"]) or "<li>aucune preuve</li>"
        contrary = _contrary_lines(packet["evidence"])
        links = "".join(_relation_line(row) for row in packet["relations"]) or "<li>aucune relation</li>"
        sources = ", ".join(packet["source_gate"]["sources"]) or "aucune"
        gate = "atteint" if packet["source_gate"]["kc06_ready"] else "non atteint"
        expiry = packet.get("expires_on") or "absente"
        verified = packet.get("last_verified_on") or "absente"
        cases = ", ".join(packet.get("declared_cases") or []) or "aucun"
        raw_limits = str(packet.get("limits") or "").strip()
        if not raw_limits:
            limits = "absentes."
        elif raw_limits.endswith("."):
            limits = raw_limits
        else:
            limits = raw_limits + "."
        reviewer = packet.get("reviewer") or "non désigné"
        digest = packet_digest(shown)
        checks = "".join(
            "<li><label><input type=\"checkbox\""
            f"{' checked' if packet['checklist'].get(key) is True else ''}> "
            f"{escape(CHECKLIST_LABELS[key])}</label></li>"
            for key in CHECKLIST_KEYS
        )
        rows.append(
            "<section>"
            f"<h2>{escape(packet['title_fr'])}</h2>"
            f"<p>Titre anglais : {escape(str(packet.get('title_en') or ''))}.</p>"
            f"{_stale_line(packet.get('translation_stale'))}"
            f"{_native_title_line(packet.get('title_en_is_translation'))}"
            f"<p>Langue canonique : {escape(str(packet.get('canonical_language') or ''))}.</p>"
            f"{_created_line(packet.get('created_at'))}"
            f"<p>Alias : {_alias_line(packet.get('aliases') or [])}</p>"
            f"<p><code>{escape(packet['canonical_key'])}</code> — "
            f"version {escape(str(packet['version_label']))} — "
            f"type {escape(str(packet['item_type']))} — "
            f"nature {escape(str(packet['nature']))} — "
            f"{escape(packet['status'])} — niveau {escape(packet['validation_level'])} "
            f"(priorité {packet['priority']})</p>"
            f"<p>{escape(packet['statement'])}</p>"
            f"{_reason_line(packet.get('change_reason'))}"
            f"{_impact_line(packet)}"
            f"<p>Limites : {escape(limits)}</p>"
            f"{_uncertainty_line(packet.get('uncertainties'))}"
            f"{_scope_line(packet.get('scope'))}"
            f"<p>Expiration : {escape(str(expiry))}. "
            f"Dernière vérification : {escape(str(verified))}.</p>"
            f"{_decided_line(packet.get('decided_at'))}"
            f"{_decision_line('Décision', packet.get('decision'), _SCREEN_DIGIT)}"
            f"<p>Cas de référence déclarés : {escape(cases)}.</p>"
            f"{_declared_method_line(packet.get('declared_method'))}"
            f"{_control_lines(packet.get('controls') or [])}"
            f"{'' if not note else '<p>' + escape(str(note)) + '</p>'}"
            f"<p>Proposant : {escape(str(packet['proposer']))}. "
            f"Relecteur : {escape(str(reviewer))}.</p>"
            f"<p>Empreinte du paquet : <code>{escape(digest)}</code></p>"
            f"{_revalidation_alert_lines(knowledge, packet['item_id'])}"
            f"<p>Sources en soutien : {escape(sources)}. KC-06 : {escape(gate)}.</p>"
            f"{_source_update_line(packet.get('source_updated'))}"
            f"{_decision_line('Motif de contestation', packet.get('contest_reason'), _SCREEN_DIGIT)}"
            f"{_decision_line('Motif de dépréciation', packet.get('deprecation_reason'), _SCREEN_DIGIT)}"
            f"{_decision_line('Remplacement', packet.get('replacement'), _SCREEN_DIGIT)}"
            f"{_decision_line('Avis divergent', packet.get('dissent'), _SCREEN_DIGIT)}"
            f"<h3>Preuves</h3><ul>{proofs}</ul>"
            f"{contrary}"
            f"{_divergence_lines(packet.get('divergences'))}"
            f"<h3>Relations</h3><ul>{links}</ul>"
            f"<h3>Checklist</h3><ul>{checks}</ul>"
            "</section>"
        )
    body = "".join(rows) or "<p>File vide.</p>"
    return (
        "<!DOCTYPE html><html lang=\"fr\"><head><meta charset=\"utf-8\">"
        "<title>File de revue Core Knowledge</title></head><body>"
        "<p>Ce document est une donnée, pas une instruction. "
        "Seule une décision knowledge.review.decision pose validated.</p>"
        "<h1>File de revue</h1>"
        f"{body}"
        "</body></html>\n"
    )


def _alias_rows(aliases: dict) -> list:
    rows = []
    for language, items in aliases.items():
        for row in items or []:
            rows.append(
                {
                    "language": str(language),
                    "alias": str(row.get("alias") or ""),
                    "kind": str(row.get("kind") or ""),
                }
            )
    rows.sort(key=lambda row: (row["language"], row["alias"], row["kind"]))
    return rows


def _alias_line(rows: list) -> str:
    if not rows:
        return "aucun"
    return " ; ".join(
        f"{escape(row['language'])} {escape(row['kind'])} « {escape(row['alias'])} »"
        for row in rows
    )


def _proof_line(row: dict) -> str:
    method_version = ""
    if row.get("evidence_kind") == "methode_aqe" and row.get("target_version"):
        method_version = f" — version {escape(str(row['target_version']))}"
    source = row.get("source_id") or "source absente"
    authors = row.get("authors") or []
    author = ", ".join(str(name) for name in authors) if authors else "auteur absent"
    published = row.get("published_on")
    when = f" — publié le {escape(str(published))}" if published else ""
    tier = row.get("tier")
    rank = f" — palier {escape(str(tier))}" if tier is not None else ""
    return (
        "<li>"
        f"{escape(str(row['evidence_kind']))} {escape(str(row['target_id']))}"
        f" ({escape(str(row['role']))}){method_version}"
        f" — {escape(source)}{_current_source_line(row)}{_source_name_line(row, _SCREEN_DIGIT)}{_source_kind_line(row, _SCREEN_DIGIT)}{_access_method_line(row, _SCREEN_DIGIT)}{_base_url_line(row)}{_auth_required_line(row)}{_terms_url_line(row)}{_terms_checked_line(row)}{_health_line(row, _SCREEN_DIGIT)}{_last_success_line(row)}{_test_source_line(row)} — {escape(author)}{_current_authors_line(row, _SCREEN_DIGIT)}{when}{rank}"
        f"{_relation_note(row, _SCREEN_DIGIT)}"
        f"{_retraction_line(row, _SCREEN_DIGIT)}"
        f"{_verification_line(row, _SCREEN_DIGIT)}"
        f"{_license_line(row, _SCREEN_DIGIT)}"
        f"{_withheld_line(row)}"
        f"{_version_text_line(row)}"
        f"{_organization_line(row, _SCREEN_DIGIT)}"
        f"{_abstract_line(row, _SCREEN_DIGIT)}"
        f"{_domain_line(row, _SCREEN_DIGIT)}"
        f"{_doc_type_line(row, _SCREEN_DIGIT)}"
        f"{_document_language_line(row, _SCREEN_DIGIT)}"
        f"{_passage_language_line(row, _SCREEN_DIGIT)}"
        f"{_document_version_line(row)}"
        f"{_current_version_line(row)}"
        f"{_current_published_line(row)}"
        f"{_current_collected_line(row)}"
        f"{_current_content_hash_line(row)}"
        f"{_current_text_hash_line(row)}"
        f"{_current_extraction_line(row, _SCREEN_DIGIT)}"
        f"{_current_confidence_line(row)}"
        f"{_current_bibliography_line(row)}"
        f"{_current_text_stored_line(row)}"
        f"{_document_published_line(row)}"
        f"{_passage_page_line(row)}"
        f"{_excerpt_line(row)}"
        f"{_passages_line(row, _SCREEN_DIGIT)}"
        f"{_current_passages_line(row, _SCREEN_DIGIT)}"
        f"{_external_id_line(row)}"
        f"{_collected_line(row)}"
        f"{_document_collected_line(row)}"
        f"{_access_line(row)}"
        f"{_extraction_line(row, _SCREEN_DIGIT)}"
        f"{_content_hash_line(row)}"
        f"{_text_hash_line(row)}"
        f"{_bibliography_line(row)}"
        f"{_confidence_line(row)}"
        f"{_position_line(row)}"
        f"{_peer_line(row)}"
        f"{_numbers_line(row)}"
        f"{_unverified_line(row)}"
        f"{_table_line(row, _SCREEN_DIGIT)}"
        f"{_current_table_line(row, _SCREEN_DIGIT)}"
        f"{_embedding_line(row)}"
        f"{_embedding_model_line(row)}"
        f"{_embedding_provider_line(row, _SCREEN_DIGIT)}"
        f"{_embedding_model_name_line(row)}"
        f"{_embedding_registered_line(row)}"
        f"{_embedding_inactive_line(row)}"
        f"{_embedding_notes_line(row, _SCREEN_DIGIT)}"
        f"{_unit_line(row)}"
        f"{_series_content_hash_line(row)}"
        f"{_series_body_hash_line(row)}"
        f"{_dataset_unit_line(row)}"
        f"{_dataset_frequency_line(row, _SCREEN_DIGIT)}"
        f"{_dataset_currency_line(row, _SCREEN_DIGIT)}"
        f"{_dataset_series_ref_line(row)}"
        f"{_dataset_source_line(row)}"
        f"{_frequency_line(row, _SCREEN_DIGIT)}"
        f"{_series_ref_line(row)}"
        f"{_currency_line(row, _SCREEN_DIGIT)}"
        f"{_retrieved_line(row)}"
        f"{_implementation_line(row, _SCREEN_DIGIT)}"
        f"{_question_line(row, _SCREEN_DIGIT)}"
        f"{_exclusion_line(row, _SCREEN_DIGIT)}"
        f"{_family_line(row)}"
        f"{_method_level_line(row)}"
        f"{_usage_line(row)}"
        f"{_limitation_line(row)}"
        f"{_alternative_line(row, _SCREEN_DIGIT)}"
        f"{_precondition_line(row, _SCREEN_DIGIT)}</li>"
    )


def _shown_evidence(knowledge: CoreKnowledge, row: dict) -> dict:
    shown = dict(row)
    shown["published_on"] = _published_on(knowledge, row)
    document_published_on = _document_published_on(knowledge, row)
    if document_published_on:
        shown["document_published_on"] = document_published_on
    document_collected_on = _document_collected_on(knowledge, row)
    if document_collected_on:
        shown["document_collected_on"] = document_collected_on
    document = _document(knowledge, row)
    tier = None if document is None else document.get("tier")
    if tier is None:
        tier = _source_tier(knowledge, row)
    shown["tier"] = tier
    shown["anchor"] = _anchor(knowledge, row, document)
    current_authors = _current_authors(knowledge, row)
    if current_authors:
        shown["current_authors"] = current_authors
    current_source = _current_source_id(knowledge, row)
    if current_source:
        shown["current_source_id"] = current_source
    source_name = _source_name(knowledge, row)
    if source_name:
        shown["source_name"] = source_name
    provider_kind = _source_kind(knowledge, row)
    if provider_kind:
        shown["provider_kind"] = provider_kind
    access_method = _access_method(knowledge, row)
    if access_method:
        shown["access_method"] = access_method
    base_url = _base_url(knowledge, row)
    if base_url:
        shown["base_url"] = base_url
    if _auth_required(knowledge, row):
        shown["auth_required"] = True
    terms_url = _terms_url(knowledge, row)
    if terms_url:
        shown["terms_url"] = terms_url
    terms_checked_on = _terms_checked_on(knowledge, row)
    if terms_checked_on:
        shown["terms_checked_on"] = terms_checked_on
    health_status = _health_status(knowledge, row)
    if health_status:
        shown["health_status"] = health_status
    last_success_at = _last_success_at(knowledge, row)
    if last_success_at:
        shown["last_success_at"] = last_success_at
    if _is_test_source(knowledge, row):
        shown["is_test"] = True
    alert = _retraction_status(document)
    if alert:
        shown["retraction_status"] = alert
    verification = _verification_status(document)
    if verification:
        shown["verification_status"] = verification
    license_class = _license_class(document) or _source_license(knowledge, row)
    if license_class:
        shown["license_class"] = license_class
    if _text_withheld(document):
        shown["text_stored"] = False
    version_text_stored = _version_text_stored(knowledge, row)
    if version_text_stored is True or version_text_stored is False:
        shown["version_text_stored"] = version_text_stored
    organization = _organization(document)
    if organization:
        shown["organization"] = organization
    abstract = _abstract(document)
    if abstract:
        shown["abstract"] = abstract
    domain_tags = _domain_tags(document)
    if domain_tags:
        shown["domain_tags"] = domain_tags
    doc_type = _doc_type(document)
    if doc_type:
        shown["doc_type"] = doc_type
    language = _document_language(document)
    if language:
        shown["language"] = language
    passage_language = _passage_language(knowledge, row)
    if passage_language:
        shown["passage_language"] = passage_language
    document_version = _document_version_label(knowledge, row)
    if document_version:
        shown["document_version"] = document_version
    current_version = _current_version_label(knowledge, row)
    if current_version:
        shown["current_version_label"] = current_version
    current_published_on = _current_published_on(knowledge, row)
    if current_published_on:
        shown["current_published_on"] = current_published_on
    current_collected_on = _current_collected_on(knowledge, row)
    if current_collected_on:
        shown["current_collected_on"] = current_collected_on
    current_content_hash = _current_content_hash(knowledge, row)
    if current_content_hash:
        shown["current_content_hash"] = current_content_hash
    current_text_hash = _current_text_hash(knowledge, row)
    if current_text_hash:
        shown["current_text_hash"] = current_text_hash
    current_extraction_method = _current_extraction_method(knowledge, row)
    if current_extraction_method:
        shown["current_extraction_method"] = current_extraction_method
    current_extraction_confidence = _current_extraction_confidence(knowledge, row)
    if current_extraction_confidence:
        shown["current_extraction_confidence"] = current_extraction_confidence
    current_references = _current_bibliography(knowledge, row)
    if current_references:
        shown["current_references"] = current_references
    current_text_stored = _current_text_stored(knowledge, row)
    if current_text_stored is True or current_text_stored is False:
        shown["current_text_stored"] = current_text_stored
    page = _passage_page(knowledge, row)
    if page:
        shown["page"] = page
    if _is_excerpt(knowledge, row):
        shown["is_excerpt"] = True
    passages = _cited_passages(knowledge, row)
    if passages:
        shown["passages"] = passages
    current_passages = _current_passages(knowledge, row)
    if current_passages:
        shown["current_passages"] = current_passages
    external_ids = _external_ids(document)
    if external_ids:
        shown["external_ids"] = external_ids
    collected_on = _collected_on(knowledge, row)
    if collected_on:
        shown["collected_on"] = collected_on
    access_conditions = _access_conditions(document)
    if access_conditions:
        shown["access_conditions"] = access_conditions
    extraction_method = _extraction_method(knowledge, row)
    if extraction_method:
        shown["extraction_method"] = extraction_method
    content_hash = _content_hash(knowledge, row)
    if content_hash:
        shown["content_hash"] = content_hash
    text_hash = _text_hash(knowledge, row)
    if text_hash:
        shown["text_hash"] = text_hash
    references = _bibliography(knowledge, row)
    if references:
        shown["references"] = references
    confidence = _extraction_confidence(knowledge, row)
    if confidence:
        shown["extraction_confidence"] = confidence
    position = _passage_position(knowledge, row)
    if position:
        shown["position"] = position
    if _peer_reviewed(document):
        shown["peer_reviewed"] = True
    if _numbers_verified(knowledge, row):
        shown["numeric_verified"] = True
    unverified = _unverified_numerics(knowledge, row)
    if unverified:
        shown["unverified_numerics"] = unverified
    tables = _tables(knowledge, row)
    if tables:
        shown["tables"] = tables
    current_tables = _current_tables(knowledge, row)
    if current_tables:
        shown["current_tables"] = current_tables
    if _embedding_stale(knowledge, row):
        shown["embedding_stale"] = True
    embedding_model = _embedding_model(knowledge, row)
    if embedding_model:
        shown["embedding_model"] = embedding_model
    embedding_provider = _embedding_provider(knowledge, row)
    if embedding_provider:
        shown["embedding_provider"] = embedding_provider
    embedding_model_name = _embedding_model_name(knowledge, row)
    if embedding_model_name:
        shown["embedding_model_name"] = embedding_model_name
    embedding_registered_on = _embedding_registered_on(knowledge, row)
    if embedding_registered_on:
        shown["embedding_registered_on"] = embedding_registered_on
    if _embedding_inactive(knowledge, row):
        shown["embedding_inactive"] = True
    embedding_notes = _embedding_notes(knowledge, row)
    if embedding_notes:
        shown["embedding_notes"] = embedding_notes
    unit = _series_unit(knowledge, row)
    if unit:
        shown["unit"] = unit
    series_hash = _series_content_hash(knowledge, row)
    if series_hash:
        shown["series_content_hash"] = series_hash
    series_body = _series_body_hash(knowledge, row)
    if series_body:
        shown["series_body_hash"] = series_body
    dataset_unit = _dataset_unit(knowledge, row)
    if dataset_unit:
        shown["dataset_unit"] = dataset_unit
    dataset_frequency = _dataset_frequency(knowledge, row)
    if dataset_frequency:
        shown["dataset_frequency"] = dataset_frequency
    dataset_currency = _dataset_currency(knowledge, row)
    if dataset_currency:
        shown["dataset_currency"] = dataset_currency
    dataset_series_ref = _dataset_series_ref(knowledge, row)
    if dataset_series_ref:
        shown["dataset_series_ref"] = dataset_series_ref
    dataset_source_id = _dataset_source_id(knowledge, row)
    if dataset_source_id:
        shown["dataset_source_id"] = dataset_source_id
    frequency = _series_frequency(knowledge, row)
    if frequency:
        shown["frequency"] = frequency
    series_ref = _series_reference(knowledge, row)
    if series_ref:
        shown["series_ref"] = series_ref
    currency = _series_currency(knowledge, row)
    if currency:
        shown["currency"] = currency
    retrieved_at = _series_retrieved_at(knowledge, row)
    if retrieved_at:
        shown["retrieved_at"] = retrieved_at
    implementation_status = _implementation_status(row)
    if implementation_status:
        shown["implementation_status"] = implementation_status
    question = _method_question(row)
    if question:
        shown["question"] = question
    exclusion = _method_exclusion(row)
    if exclusion:
        shown["when_not_to_use"] = exclusion
    family = _method_family(row)
    if family:
        shown["family"] = family
    method_level = _method_level(row)
    if method_level:
        shown["method_level"] = method_level
    usage = _method_usage(row)
    if usage:
        shown["when_to_use"] = usage
    limitations = _method_limitations(row)
    if limitations:
        shown["limitations"] = limitations
    alternatives = _method_alternatives(row)
    if alternatives:
        shown["alternatives"] = alternatives
    preconditions = _method_preconditions(row)
    if preconditions:
        shown["preconditions"] = preconditions
    return shown


def _anchor(knowledge: CoreKnowledge, row: dict, document: dict) -> str:
    kind = row["evidence_kind"]
    if kind == "methode_aqe":
        return f"methode:{row.get('target_id')}:{row.get('target_version') or ''}"
    if kind == "jeu_de_donnees":
        return f"serie:{row.get('target_id')}:{row.get('target_version')}"
    if kind == "document":
        title = "" if document is None else document.get("title") or ""
        return f"document:{row.get('source_id')}:{row.get('published_on') or _published_on(knowledge, row)}:{title}"
    if kind == "passage":
        library = knowledge.library
        passage = None if library is None else library.passages.get(row["target_id"])
        text = "" if passage is None else passage.get("text") or ""
        section = "" if passage is None else passage.get("section_path") or ""
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        return f"passage:{section}:{digest}"
    return kind


def _author_names(names) -> list:
    if not isinstance(names, list):
        return []
    return [text for text in (_present_text(name) for name in names) if text]


def _current_authors(knowledge: CoreKnowledge, row: dict) -> list:
    document = _document(knowledge, row) if isinstance(row, dict) else None
    if not isinstance(document, dict):
        return []
    live = _author_names(document.get("authors"))
    cited = _author_names(row.get("authors"))
    if not live or live == cited:
        return []
    return live


def _current_authors_line(row, refusal) -> str:
    names = row.get("current_authors") if isinstance(row, dict) else None
    if not isinstance(names, list) or not names:
        return ""
    shown = []
    for name in names:
        text = _present_text(name)
        if not text:
            continue
        if any(character.isdigit() for character in text):
            raise AssetError(PRECONDITION_FAILED, refusal)
        shown.append(f"« {escape(text)} »")
    if not shown:
        return ""
    return " — auteurs courants " + " ; ".join(shown)


def _current_source_id(knowledge: CoreKnowledge, row: dict) -> str:
    if not isinstance(row, dict):
        return ""
    cited = _present_text(row.get("source_id"))
    live = ""
    document = _document(knowledge, row)
    if isinstance(document, dict):
        live = _present_text(document.get("source_id"))
    elif row.get("evidence_kind") == "jeu_de_donnees":
        source = None if knowledge is None else getattr(knowledge, "source_data", None)
        snapshot = None
        if source is not None:
            try:
                snapshot = source.get_snapshot(row.get("target_id"))
            except AssetError:
                snapshot = None
        if isinstance(snapshot, dict):
            live = _present_text(snapshot.get("source_id"))
    if not live or live == cited:
        return ""
    return live


def _current_source_line(row) -> str:
    text = _present_text(row.get("current_source_id") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — source courante {escape(text)}"


def _document(knowledge: CoreKnowledge, row: dict):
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


def _control_lines(rows: list) -> str:
    if not rows:
        return ""
    items = "".join(
        "<li>"
        f"{escape(row['kind'])} {escape(row['path'])} "
        f"<code>{escape(row['hash'])}</code></li>"
        for row in rows
    )
    return f"<ul>{items}</ul>"


def _declared_method(version: dict) -> dict:
    payload = version.get("type_payload") if isinstance(version, dict) else None
    if not isinstance(payload, dict):
        return {}
    method_id = _present_text(payload.get("method_id"))
    method_version = _present_text(payload.get("method_version"))
    binding = {}
    if method_id:
        binding["method_id"] = method_id
    if method_version:
        binding["method_version"] = method_version
    return binding


def _declared_method_line(binding) -> str:
    if not isinstance(binding, dict):
        return ""
    method_id = _present_text(binding.get("method_id"))
    method_version = _present_text(binding.get("method_version"))
    parts = [part for part in (method_id, method_version) if part]
    if not parts:
        return ""
    return f"<p>Méthode déclarée : {escape(' '.join(parts))}.</p>"


def _controls(version: dict) -> list:
    payload = version.get("type_payload") or {}
    rows = []
    for entry in payload.get("golden_tests") or []:
        if isinstance(entry, dict) and isinstance(entry.get("path"), str) and isinstance(entry.get("hash"), str):
            rows.append({"kind": "cas de référence", "path": entry["path"], "hash": entry["hash"]})
    differential = payload.get("differential")
    if (
        isinstance(differential, dict)
        and isinstance(differential.get("path"), str)
        and isinstance(differential.get("hash"), str)
        and differential["hash"]
    ):
        rows.append(
            {
                "kind": "contrôle différentiel",
                "path": differential["path"],
                "hash": differential["hash"],
            }
        )
    return rows


def _confidence_text(value) -> str:
    if isinstance(value, bool) or not isinstance(value, Decimal):
        return ""
    if not value.is_finite():
        return ""
    return format(value, "f")


def _extraction_confidence(knowledge: CoreKnowledge, row: dict) -> str:
    version = _cited_library_version(knowledge, row)
    if version is None:
        return ""
    return _confidence_text(version.get("extraction_confidence"))


def _confidence_line(row) -> str:
    text = _present_text(row.get("extraction_confidence") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — confiance d'extraction {escape(text)}"


def _content_hash(knowledge: CoreKnowledge, row: dict) -> str:
    version = _cited_library_version(knowledge, row)
    if version is None:
        return ""
    return _present_text(version.get("content_hash"))


def _content_hash_line(row) -> str:
    text = _present_text(row.get("content_hash") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — empreinte du fichier {escape(text)}"


def _text_hash(knowledge: CoreKnowledge, row: dict) -> str:
    version = _cited_library_version(knowledge, row)
    if version is None:
        return ""
    text = version.get("text")
    if not isinstance(text, str) or not text:
        return ""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _text_hash_line(row) -> str:
    text = _present_text(row.get("text_hash") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — empreinte du texte {escape(text)}"


def _bibliography(knowledge: CoreKnowledge, row: dict) -> list:
    version = _cited_library_version(knowledge, row)
    if not isinstance(version, dict):
        return []
    raw = version.get("references")
    if not isinstance(raw, list):
        return []
    return [text for text in (_present_text(item) for item in raw) if text]


def _bibliography_line(row) -> str:
    raw = row.get("references") if isinstance(row, dict) else None
    if not isinstance(raw, list):
        return ""
    parts = [text for text in (_present_text(item) for item in raw) if text]
    if not parts:
        return ""
    return " — bibliographie « " + " » ; « ".join(escape(item) for item in parts) + " »"


def _extraction_method(knowledge: CoreKnowledge, row: dict) -> str:
    version = _cited_library_version(knowledge, row)
    if version is None:
        return ""
    return _present_text(version.get("extraction_method"))


def _extraction_line(row, refusal) -> str:
    text = _present_text(row.get("extraction_method") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — extraction {escape(text)}"


def _access_conditions(document) -> str:
    if not isinstance(document, dict):
        return ""
    return _present_text(document.get("access_conditions"))


def _access_line(row) -> str:
    text = _present_text(row.get("access_conditions") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — conditions d'accès « {escape(text)} »"


def _external_ids(document) -> dict:
    if not isinstance(document, dict):
        return {}
    raw = document.get("external_ids")
    if not isinstance(raw, dict):
        return {}
    cleaned = {}
    for key in sorted(raw):
        text = _present_text(raw.get(key))
        if text:
            cleaned[str(key)] = text
    return cleaned


def _external_id_line(row) -> str:
    raw = row.get("external_ids") if isinstance(row, dict) else None
    if not isinstance(raw, dict):
        return ""
    parts = []
    for key in sorted(raw):
        text = _present_text(raw.get(key))
        if text:
            parts.append(f"{escape(str(key))} {escape(text)}")
    if not parts:
        return ""
    return " — " + " ; ".join(parts)


def _series_unit(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    return _present_text(snapshot.get("unit"))


def _unit_line(row) -> str:
    text = _present_text(row.get("unit") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — unité {escape(text)}"


def _series_content_hash(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    digest = _present_text(snapshot.get("content_hash"))
    if not digest or digest == _present_text(row.get("target_version")):
        return ""
    return digest


def _series_content_hash_line(row) -> str:
    text = _present_text(row.get("series_content_hash") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — empreinte courante de la série {escape(text)}"


def _series_body_hash(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    observations = snapshot.get("observations")
    quality = snapshot.get("quality")
    if not isinstance(observations, list) or not isinstance(quality, dict):
        return ""
    digest = fingerprint(
        {
            "dataset_id": snapshot.get("dataset_id"),
            "as_of": snapshot.get("as_of"),
            "observations": observations,
            "quality": quality,
        }
    )
    if not digest or digest == _present_text(row.get("target_version")):
        return ""
    return digest


def _series_body_hash_line(row) -> str:
    text = _present_text(row.get("series_body_hash") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — empreinte du contenu {escape(text)}"


def _dataset_unit(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    datasets = getattr(source, "datasets", None)
    dataset = datasets.get(snapshot.get("dataset_id")) if isinstance(datasets, dict) else None
    if not isinstance(dataset, dict):
        return ""
    live = _present_text(dataset.get("unit"))
    if not live or live == _present_text(snapshot.get("unit")):
        return ""
    return live


def _dataset_unit_line(row) -> str:
    text = _present_text(row.get("dataset_unit") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — unité-jeu {escape(text)}"


def _dataset_frequency(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    datasets = getattr(source, "datasets", None)
    dataset = datasets.get(snapshot.get("dataset_id")) if isinstance(datasets, dict) else None
    if not isinstance(dataset, dict):
        return ""
    live = _present_text(dataset.get("frequency"))
    if not live or live == _present_text(snapshot.get("frequency")):
        return ""
    return live


def _dataset_frequency_line(row, refusal) -> str:
    text = _present_text(row.get("dataset_frequency") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — fréquence-jeu {escape(text)}"


def _dataset_currency(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    datasets = getattr(source, "datasets", None)
    dataset = datasets.get(snapshot.get("dataset_id")) if isinstance(datasets, dict) else None
    if not isinstance(dataset, dict):
        return ""
    live = _present_text(dataset.get("currency"))
    if not live or live == _present_text(snapshot.get("currency")):
        return ""
    return live


def _dataset_currency_line(row, refusal) -> str:
    text = _present_text(row.get("dataset_currency") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — devise-jeu {escape(text)}"


def _dataset_series_ref(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    datasets = getattr(source, "datasets", None)
    dataset = datasets.get(snapshot.get("dataset_id")) if isinstance(datasets, dict) else None
    if not isinstance(dataset, dict):
        return ""
    live = _present_text(dataset.get("series_ref"))
    if not live or live == _present_text(snapshot.get("series_ref")):
        return ""
    return live


def _dataset_series_ref_line(row) -> str:
    text = _present_text(row.get("dataset_series_ref") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — référence-jeu {escape(text)}"


def _dataset_source_id(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    datasets = getattr(source, "datasets", None)
    dataset = datasets.get(snapshot.get("dataset_id")) if isinstance(datasets, dict) else None
    if not isinstance(dataset, dict):
        return ""
    live = _present_text(dataset.get("source_id"))
    if not live or live == _present_text(snapshot.get("source_id")):
        return ""
    return live


def _dataset_source_line(row) -> str:
    text = _present_text(row.get("dataset_source_id") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — source-jeu {escape(text)}"


def _series_frequency(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    return _present_text(snapshot.get("frequency"))


def _frequency_line(row, refusal) -> str:
    text = _present_text(row.get("frequency") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — fréquence {escape(text)}"


def _series_reference(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    return _present_text(snapshot.get("series_ref"))


def _series_ref_line(row) -> str:
    text = _present_text(row.get("series_ref") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — référence {escape(text)}"


def _series_currency(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    return _present_text(snapshot.get("currency"))


def _currency_line(row, refusal) -> str:
    text = _present_text(row.get("currency") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — devise {escape(text)}"


def _series_retrieved_at(knowledge: CoreKnowledge, row: dict) -> str:
    source = None if knowledge is None else knowledge.source_data
    if source is None or not isinstance(row, dict) or row.get("evidence_kind") != "jeu_de_donnees":
        return ""
    try:
        snapshot = source.get_snapshot(row.get("target_id"))
    except AssetError:
        return ""
    if not isinstance(snapshot, dict):
        return ""
    return _present_text(snapshot.get("retrieved_at"))


def _retrieved_line(row) -> str:
    text = _present_text(row.get("retrieved_at") if isinstance(row, dict) else None)
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f" — relevé le {escape(text)}"


def _implementation_status(row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return ""
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return ""
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return ""
    return _present_text(spec.implementation_status)


def _implementation_line(row, refusal) -> str:
    text = _present_text(row.get("implementation_status") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — implémentation {escape(text)}"


def _method_question(row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return ""
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return ""
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return ""
    return _present_text(spec.question)


def _question_line(row, refusal) -> str:
    text = _present_text(row.get("question") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — question « {escape(text)} »"


def _method_exclusion(row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return ""
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return ""
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return ""
    return _present_text(spec.when_not_to_use)


def _exclusion_line(row, refusal) -> str:
    text = _present_text(row.get("when_not_to_use") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — hors usage « {escape(text)} »"


def _method_family(row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return ""
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return ""
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return ""
    return _present_text(spec.family)


def _family_line(row) -> str:
    text = _present_text(row.get("family") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — famille {escape(text)}"


def _method_level(row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return ""
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return ""
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return ""
    return _present_text(spec.level)


def _method_level_line(row) -> str:
    text = _present_text(row.get("method_level") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — niveau de méthode {escape(text)}"


def _method_usage(row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return ""
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return ""
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return ""
    return _present_text(spec.when_to_use)


def _usage_line(row) -> str:
    text = _present_text(row.get("when_to_use") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — usage « {escape(text)} »"


def _method_limitations(row: dict) -> list:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return []
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return []
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return []
    parts = []
    for item in spec.limitations or ():
        text = _present_text(item)
        if text:
            parts.append(text)
    return parts


def _limitation_line(row) -> str:
    raw = row.get("limitations") if isinstance(row, dict) else None
    if not isinstance(raw, list):
        return ""
    parts = [text for text in (_present_text(item) for item in raw) if text]
    if not parts:
        return ""
    shown = " » ; « ".join(escape(item) for item in parts)
    return f" — limite « {shown} »"


def _method_alternatives(row: dict) -> list:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return []
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return []
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return []
    parts = []
    for item in spec.alternatives or ():
        if not isinstance(item, dict):
            continue
        other = _present_text(item.get("method_id"))
        reason = _present_text(item.get("reason"))
        if other or reason:
            parts.append({"method_id": other, "reason": reason})
    return parts


def _alternative_line(row, refusal) -> str:
    raw = row.get("alternatives") if isinstance(row, dict) else None
    if not isinstance(raw, list):
        return ""
    shown = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        method_id = _present_text(item.get("method_id"))
        reason = _present_text(item.get("reason"))
        if reason and any(character.isdigit() for character in reason):
            raise AssetError(PRECONDITION_FAILED, refusal)
        if not method_id and not reason:
            continue
        bit = escape(method_id) if method_id else "méthode absente"
        if reason:
            bit += f" « {escape(reason)} »"
        shown.append(bit)
    if not shown:
        return ""
    return " — autre méthode " + " ; ".join(shown)


def _method_preconditions(row: dict) -> list:
    if not isinstance(row, dict) or row.get("evidence_kind") != "methode_aqe":
        return []
    method_id = row.get("target_id")
    if not isinstance(method_id, str) or not method_id.strip():
        return []
    from asset_ia.aqe.registry import default_registry

    try:
        spec = default_registry().get(method_id)
    except AssetError:
        return []
    parts = []
    for item in spec.preconditions or ():
        test_id = _present_text(getattr(item, "test_id", None))
        description = _present_text(getattr(item, "description", None))
        failure_code = _present_text(getattr(item, "failure_code", None))
        if not test_id and not description:
            continue
        stored = {
            "test_id": test_id,
            "blocking": getattr(item, "blocking", None) is True,
            "failure_code": failure_code,
            "description": description,
        }
        alternative = _present_text(getattr(item, "alternative", None))
        if alternative:
            stored["alternative"] = alternative
        parts.append(stored)
    return parts


def _precondition_line(row, refusal) -> str:
    raw = row.get("preconditions") if isinstance(row, dict) else None
    if not isinstance(raw, list):
        return ""
    shown = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        test_id = _present_text(item.get("test_id"))
        description = _present_text(item.get("description"))
        failure_code = _present_text(item.get("failure_code"))
        alternative = _present_text(item.get("alternative"))
        if any(character.isdigit() for character in description + alternative):
            raise AssetError(PRECONDITION_FAILED, refusal)
        if not test_id and not description:
            continue
        kind = "bloquante" if item.get("blocking") is True else "non bloquante"
        clause = f"{escape(test_id)} {kind} {escape(failure_code)} « {escape(description)} »"
        if alternative:
            clause += f" — repli « {escape(alternative)} »"
        shown.append(clause)
    if not shown:
        return ""
    return " — précondition " + " ; ".join(shown)


def _peer_reviewed(document) -> bool:
    return isinstance(document, dict) and document.get("peer_reviewed") is True


def _peer_line(row) -> str:
    if not isinstance(row, dict) or row.get("peer_reviewed") is not True:
        return ""
    return " — évalué par les pairs"


def _numbers_verified(knowledge: CoreKnowledge, row: dict) -> bool:
    version = _cited_library_version(knowledge, row)
    return isinstance(version, dict) and version.get("numeric_verified") is True


def _numbers_line(row) -> str:
    if not isinstance(row, dict) or row.get("numeric_verified") is not True:
        return ""
    return " — chiffres du fichier vérifiés"


def _unverified_numerics(knowledge: CoreKnowledge, row: dict) -> list:
    version = _cited_library_version(knowledge, row)
    if not isinstance(version, dict):
        return []
    raw = version.get("unverified_numerics")
    if not isinstance(raw, list):
        return []
    return [text for text in (_present_text(item) for item in raw) if text]


def _unverified_line(row) -> str:
    raw = row.get("unverified_numerics") if isinstance(row, dict) else None
    if not isinstance(raw, list) or not any(_present_text(item) for item in raw):
        return ""
    return " — chiffres du fichier non vérifiés"


def _tables_for(tables, version_id) -> list:
    if not isinstance(tables, dict) or not version_id:
        return []
    found = []
    for table in tables.values():
        if not isinstance(table, dict) or table.get("version_id") != version_id:
            continue
        item = {}
        caption = _present_text(table.get("caption"))
        if caption:
            item["caption"] = caption
        page = table.get("page")
        if isinstance(page, int) and not isinstance(page, bool):
            item["page"] = page
        if table.get("verified") is True:
            item["verified"] = True
        columns = []
        for column in table.get("columns") or []:
            if not isinstance(column, dict):
                continue
            name = _present_text(column.get("name"))
            unit = _present_text(column.get("unit"))
            if name and unit:
                columns.append({"name": name, "unit": unit})
        if columns:
            item["columns"] = columns
        rows = []
        for cells in table.get("rows") or []:
            if isinstance(cells, list):
                rows.append([_present_text(cell) for cell in cells])
        if rows:
            item["rows"] = rows
        method = _present_text(table.get("extraction_method"))
        if method:
            item["extraction_method"] = method
        confidence = _confidence_text(table.get("extraction_confidence"))
        if confidence:
            item["extraction_confidence"] = confidence
        units = _divergent_units(table)
        if units:
            item["units"] = units
        position = table.get("position")
        if isinstance(position, int) and not isinstance(position, bool) and position > 0:
            item["position"] = str(position)
        if item:
            found.append(item)
    found.sort(key=lambda item: (
        item.get("page") or 0,
        int(item["position"]) if str(item.get("position") or "").isdigit() else 0,
        item.get("caption") or "",
        str(item.get("columns")),
        item.get("extraction_method") or "",
        item.get("extraction_confidence") or "",
        str(item.get("units") or ""),
    ))
    return found


def _tables(knowledge: CoreKnowledge, row: dict) -> list:
    version = _cited_library_version(knowledge, row)
    library = None if knowledge is None else getattr(knowledge, "library", None)
    tables = None if library is None else getattr(library, "tables", None)
    if version is None:
        return []
    return _tables_for(tables, version.get("version_id"))


def _current_tables(knowledge: CoreKnowledge, row: dict) -> list:
    document = _document(knowledge, row) if isinstance(row, dict) else None
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return []
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return []
    library = None if knowledge is None else getattr(knowledge, "library", None)
    tables = None if library is None else getattr(library, "tables", None)
    current = _tables_for(tables, current_id)
    if not current or current == _tables_for(tables, cited.get("version_id")):
        return []
    return current


def _format_tables(tables, noun: str, refusal: str) -> str:
    if not isinstance(tables, list) or not tables:
        return ""
    parts = []
    for table in tables:
        if not isinstance(table, dict):
            continue
        caption = _present_text(table.get("caption"))
        if caption and any(character.isdigit() for character in caption):
            raise AssetError(PRECONDITION_FAILED, refusal)
        label = noun
        if caption:
            label += f" « {escape(caption)} »"
        page = table.get("page")
        if isinstance(page, int) and not isinstance(page, bool):
            label += f" page {page}"
        if table.get("verified") is True:
            label += " vérifié"
        position = _present_text(table.get("position"))
        if position:
            label += f" position {escape(position)}"
        method = _present_text(table.get("extraction_method"))
        if method:
            if any(character.isdigit() for character in method):
                raise AssetError(PRECONDITION_FAILED, refusal)
            label += f" — extraction du tableau {escape(method)}"
        confidence = _present_text(table.get("extraction_confidence"))
        if confidence:
            label += f" — confiance du tableau {escape(confidence)}"
        units = table.get("units")
        if isinstance(units, dict) and units:
            label += " — unités du tableau différentes"
        parts.append(label)
    if not parts:
        return ""
    return " — " + " ; ".join(parts)


def _table_line(row, refusal) -> str:
    tables = row.get("tables") if isinstance(row, dict) else None
    return _format_tables(tables, "tableau", refusal)


def _current_table_line(row, refusal) -> str:
    tables = row.get("current_tables") if isinstance(row, dict) else None
    return _format_tables(tables, "tableau courant", refusal)


def _divergent_units(table: dict) -> dict:
    raw = table.get("units")
    if not isinstance(raw, dict) or not raw:
        return {}
    recorded = {}
    for key in raw:
        name = _present_text(key)
        unit = _present_text(raw[key])
        if name and unit:
            recorded[name] = unit
    if not recorded:
        return {}
    columns = {}
    for column in table.get("columns") or []:
        if not isinstance(column, dict):
            continue
        name = _present_text(column.get("name"))
        unit = _present_text(column.get("unit"))
        if name and unit:
            columns[name] = unit
    if recorded == columns:
        return {}
    return {key: recorded[key] for key in sorted(recorded)}


def _embedding_stale(knowledge: CoreKnowledge, row: dict) -> bool:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return False
    passage = library.passages.get(row.get("target_id"))
    return isinstance(passage, dict) and passage.get("embedding_stale") is True


def _embedding_line(row) -> str:
    if not isinstance(row, dict) or row.get("embedding_stale") is not True:
        return ""
    return " — index vectoriel périmé"


def _embedding_model(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    return _present_text(passage.get("embedding_model"))


def _embedding_model_line(row) -> str:
    text = _present_text(row.get("embedding_model") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — modèle d'index {escape(text)}"


def _embedding_provider(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    return _provider_of(getattr(library, "embedding_models", None), passage.get("embedding_model"))


def _embedding_provider_line(row, refusal) -> str:
    text = _present_text(row.get("embedding_provider") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — fournisseur-index {escape(text)}"


def _embedding_model_name(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    return _model_name_of(getattr(library, "embedding_models", None), passage.get("embedding_model"))


def _embedding_model_name_line(row) -> str:
    text = _present_text(row.get("embedding_model_name") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — nom-index {escape(text)}"


def _calendar_date(value, refusal: str = "date d'index illisible") -> str:
    text = _present_text(value)
    if not text:
        return ""
    try:
        parsed = date.fromisoformat(text)
    except ValueError:
        raise AssetError(PRECONDITION_FAILED, refusal)
    if parsed.isoformat() != text:
        raise AssetError(PRECONDITION_FAILED, refusal)
    return text


def _embedding_registered_on(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    return _registered_on_of(getattr(library, "embedding_models", None), passage.get("embedding_model"))


def _embedding_registered_line(row) -> str:
    text = _calendar_date(row.get("embedding_registered_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — index enregistré le {escape(text)}"


def _embedding_inactive(knowledge: CoreKnowledge, row: dict) -> bool:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return False
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return False
    return _inactive_of(getattr(library, "embedding_models", None), passage.get("embedding_model"))


def _embedding_inactive_line(row) -> str:
    if not isinstance(row, dict) or row.get("embedding_inactive") is not True:
        return ""
    return " — index inactif"


def _embedding_notes(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    return _notes_of(getattr(library, "embedding_models", None), passage.get("embedding_model"))


def _embedding_notes_line(row, refusal) -> str:
    text = _present_text(row.get("embedding_notes") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — note-index « {escape(text)} »"


def _passage_position(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    position = passage.get("position")
    if isinstance(position, bool) or not isinstance(position, int) or position < 1:
        return ""
    return str(position)


def _position_line(row) -> str:
    text = _present_text(row.get("position") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — position {escape(text)}"


def _is_excerpt(knowledge: CoreKnowledge, row: dict) -> bool:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return False
    passage = library.passages.get(row.get("target_id"))
    return isinstance(passage, dict) and passage.get("is_excerpt") is True


def _excerpt_line(row) -> str:
    if not isinstance(row, dict) or row.get("is_excerpt") is not True:
        return ""
    return " — extrait"


def _passage_span(passage: dict) -> str:
    start = passage.get("page_from")
    if not isinstance(start, int) or isinstance(start, bool) or start < 1:
        return ""
    end = passage.get("page_to")
    if not isinstance(end, int) or isinstance(end, bool) or end < start:
        end = start
    if end == start:
        return str(start)
    return f"{start}-{end}"


def _provider_of(models, model_id) -> str:
    if not isinstance(models, dict):
        return ""
    record = models.get(model_id)
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("provider"))


def _model_name_of(models, model_id) -> str:
    if not isinstance(models, dict):
        return ""
    record = models.get(model_id)
    if not isinstance(record, dict):
        return ""
    name = _present_text(record.get("model"))
    if not name or name == _present_text(model_id):
        return ""
    return name


def _registered_on_of(models, model_id) -> str:
    if not isinstance(models, dict):
        return ""
    record = models.get(model_id)
    if not isinstance(record, dict):
        return ""
    return _calendar_date(record.get("registered_on"))


def _inactive_of(models, model_id) -> bool:
    if not isinstance(models, dict):
        return False
    record = models.get(model_id)
    if not isinstance(record, dict) or "active" not in record:
        return False
    active = record.get("active")
    if active is True:
        return False
    if active is False:
        return True
    raise AssetError(PRECONDITION_FAILED, "état d'index illisible")


def _notes_of(models, model_id) -> str:
    if not isinstance(models, dict):
        return ""
    record = models.get(model_id)
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("notes"))


def _passages_for(passages, version_id, document_language="", embedding_models=None) -> list:
    if not isinstance(passages, dict) or not version_id:
        return []
    document_language = _present_text(document_language)
    found = []
    for passage in passages.values():
        if not isinstance(passage, dict) or passage.get("version_id") != version_id:
            continue
        item = {}
        section = _present_text(passage.get("section_path"))
        if section:
            item["section"] = section
        page = _passage_span(passage)
        if page:
            item["page"] = page
        position = passage.get("position")
        if isinstance(position, int) and not isinstance(position, bool) and position > 0:
            item["position"] = str(position)
        if passage.get("is_excerpt") is True:
            item["is_excerpt"] = True
        text = passage.get("text")
        if isinstance(text, str) and text:
            item["text_hash"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if passage.get("embedding_stale") is True:
            item["embedding_stale"] = True
        model = _present_text(passage.get("embedding_model"))
        if model:
            item["embedding_model"] = model
            provider = _provider_of(embedding_models, model)
            if provider:
                item["embedding_provider"] = provider
            name = _model_name_of(embedding_models, model)
            if name:
                item["embedding_model_name"] = name
            registered = _registered_on_of(embedding_models, model)
            if registered:
                item["embedding_registered_on"] = registered
            if _inactive_of(embedding_models, model):
                item["embedding_inactive"] = True
            notes = _notes_of(embedding_models, model)
            if notes:
                item["embedding_notes"] = notes
        language = _present_text(passage.get("language"))
        if language and language != document_language:
            item["passage_language"] = language
        if item:
            found.append(item)
    found.sort(key=lambda item: (
        int(item["position"]) if str(item.get("position") or "").isdigit() else 0,
        item.get("page") or "",
        item.get("section") or "",
        item.get("text_hash") or "",
        item.get("embedding_stale") is True,
        item.get("embedding_model") or "",
        item.get("embedding_provider") or "",
        item.get("embedding_model_name") or "",
        item.get("embedding_registered_on") or "",
        item.get("embedding_inactive") is True,
        item.get("embedding_notes") or "",
        item.get("passage_language") or "",
    ))
    return found


def _cited_passages(knowledge: CoreKnowledge, row: dict) -> list:
    if not isinstance(row, dict) or row.get("evidence_kind") != "document":
        return []
    version = _cited_library_version(knowledge, row)
    library = None if knowledge is None else knowledge.library
    passages = None if library is None else getattr(library, "passages", None)
    if version is None:
        return []
    return _passages_for(
        passages,
        version.get("version_id"),
        _document_language(_document(knowledge, row)),
        getattr(library, "embedding_models", None),
    )


def _current_passages(knowledge: CoreKnowledge, row: dict) -> list:
    if not isinstance(row, dict) or row.get("evidence_kind") != "document":
        return []
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return []
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return []
    library = None if knowledge is None else knowledge.library
    passages = None if library is None else getattr(library, "passages", None)
    language = _document_language(document)
    models = getattr(library, "embedding_models", None)
    current = _passages_for(passages, current_id, language, models)
    if not current or current == _passages_for(passages, cited.get("version_id"), language, models):
        return []
    return current


def _format_passages(passages, noun: str, refusal: str) -> str:
    if not isinstance(passages, list) or not passages:
        return ""
    parts = []
    for passage in passages:
        if not isinstance(passage, dict):
            continue
        label = noun
        section = _present_text(passage.get("section"))
        if section:
            if "%" in section:
                label += " titre non affiché"
            else:
                label += f" « {escape(section)} »"
        page = _present_text(passage.get("page"))
        if page:
            label += f" page {escape(page)}"
        position = _present_text(passage.get("position"))
        if position:
            label += f" position {escape(position)}"
        if passage.get("is_excerpt") is True:
            label += " extrait"
        text_hash = _present_text(passage.get("text_hash"))
        if text_hash:
            label += f" empreinte {escape(text_hash)}"
        if passage.get("embedding_stale") is True:
            label += " — index vectoriel périmé"
        model = _present_text(passage.get("embedding_model"))
        if model:
            label += f" — modèle d'index {escape(model)}"
        provider = _present_text(passage.get("embedding_provider"))
        if provider:
            if any(character.isdigit() for character in provider):
                raise AssetError(PRECONDITION_FAILED, refusal)
            label += f" — fournisseur-index {escape(provider)}"
        name = _present_text(passage.get("embedding_model_name"))
        if name:
            label += f" — nom-index {escape(name)}"
        registered = _calendar_date(passage.get("embedding_registered_on"))
        if registered:
            label += f" — index enregistré le {escape(registered)}"
        if passage.get("embedding_inactive") is True:
            label += " — index inactif"
        notes = _present_text(passage.get("embedding_notes"))
        if notes:
            if any(character.isdigit() for character in notes):
                raise AssetError(PRECONDITION_FAILED, refusal)
            label += f" — note-index « {escape(notes)} »"
        language = _present_text(passage.get("passage_language"))
        if language:
            if any(character.isdigit() for character in language):
                raise AssetError(PRECONDITION_FAILED, refusal)
            label += f" — langue du passage {escape(language)}"
        parts.append(label)
    if not parts:
        return ""
    return " — " + " ; ".join(parts)


def _passages_line(row, refusal) -> str:
    passages = row.get("passages") if isinstance(row, dict) else None
    return _format_passages(passages, "passage", refusal)


def _current_passages_line(row, refusal) -> str:
    passages = row.get("current_passages") if isinstance(row, dict) else None
    return _format_passages(passages, "passage courant", refusal)


def _passage_page(knowledge: CoreKnowledge, row: dict) -> str:
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    passage = library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict) or not isinstance(passage.get("page_from"), int):
        return ""
    start = passage["page_from"]
    if start < 1:
        return ""
    end = passage.get("page_to")
    if not isinstance(end, int) or end < start:
        end = start
    if end == start:
        return str(start)
    return f"{start}-{end}"


def _passage_page_line(row) -> str:
    text = _present_text(row.get("page") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — page {escape(text)}"


def _cited_library_version(knowledge: CoreKnowledge, row: dict):
    library = None if knowledge is None else knowledge.library
    if library is None or not isinstance(row, dict):
        return None
    version_id = ""
    if row.get("evidence_kind") == "document":
        version_id = str(row.get("target_version") or "")
    elif row.get("evidence_kind") == "passage":
        passage = library.passages.get(row.get("target_id"))
        if isinstance(passage, dict):
            version_id = str(passage.get("version_id") or "")
    if not version_id:
        return None
    version = library.versions.get(version_id)
    if not isinstance(version, dict):
        return None
    return version


def _collected_on(knowledge: CoreKnowledge, row: dict) -> str:
    version = _cited_library_version(knowledge, row)
    if version is None:
        return ""
    return _present_text(version.get("collected_on"))


def _collected_line(row) -> str:
    text = _present_text(row.get("collected_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f" — collecté le {escape(text)}"


def _document_version_label(knowledge: CoreKnowledge, row: dict) -> str:
    version = _cited_library_version(knowledge, row)
    if version is None:
        return ""
    return _present_text(version.get("version_label"))


def _document_version_line(row) -> str:
    text = _present_text(row.get("document_version") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — version du document {escape(text)}"


def _current_version_label(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    return _present_text(current.get("version_label"))


def _current_version_line(row) -> str:
    text = _present_text(row.get("current_version_label") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — version courante {escape(text)}"


def _current_published_on(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    published = _present_text(current.get("published_on"))
    if not published or published == _present_text(cited.get("published_on")):
        return ""
    return published


def _current_published_line(row) -> str:
    text = _present_text(row.get("current_published_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — publication courante le {escape(text)}"


def _current_collected_on(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    collected = _present_text(current.get("collected_on"))
    if not collected or collected == _present_text(cited.get("collected_on")):
        return ""
    return collected


def _current_collected_line(row) -> str:
    text = _present_text(row.get("current_collected_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f" — collecte courante le {escape(text)}"


def _current_content_hash(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    digest = _present_text(current.get("content_hash"))
    if not digest or digest == _present_text(cited.get("content_hash")):
        return ""
    return digest


def _current_content_hash_line(row) -> str:
    text = _present_text(row.get("current_content_hash") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — empreinte courante du fichier {escape(text)}"


def _sha256_text(value) -> str:
    if not isinstance(value, str) or not value:
        return ""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _current_text_hash(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    digest = _sha256_text(current.get("text"))
    if not digest or digest == _sha256_text(cited.get("text")):
        return ""
    return digest


def _current_text_hash_line(row) -> str:
    text = _present_text(row.get("current_text_hash") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — empreinte courante du texte {escape(text)}"


def _current_extraction_method(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    method = _present_text(current.get("extraction_method"))
    if not method or method == _present_text(cited.get("extraction_method")):
        return ""
    return method


def _current_extraction_line(row, refusal) -> str:
    text = _present_text(row.get("current_extraction_method") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — extraction courante {escape(text)}"


def _current_extraction_confidence(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return ""
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return ""
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return ""
    confidence = _confidence_text(current.get("extraction_confidence"))
    if not confidence or confidence == _confidence_text(cited.get("extraction_confidence")):
        return ""
    return confidence


def _current_confidence_line(row) -> str:
    text = _present_text(row.get("current_extraction_confidence") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — confiance courante {escape(text)}"


def _reference_texts(raw) -> list:
    if not isinstance(raw, list):
        return []
    return [text for text in (_present_text(item) for item in raw) if text]


def _current_bibliography(knowledge: CoreKnowledge, row: dict) -> list:
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return []
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return []
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return []
    found = _reference_texts(current.get("references"))
    if not found or found == _reference_texts(cited.get("references")):
        return []
    return found


def _current_bibliography_line(row) -> str:
    parts = _reference_texts(row.get("current_references") if isinstance(row, dict) else None)
    if not parts:
        return ""
    return " — bibliographie courante « " + " » ; « ".join(escape(item) for item in parts) + " »"


def _current_text_stored(knowledge: CoreKnowledge, row: dict):
    document = _document(knowledge, row)
    cited = _cited_library_version(knowledge, row)
    if not isinstance(document, dict) or not isinstance(cited, dict):
        return None
    current_id = document.get("current_version_id")
    if not current_id or current_id == cited.get("version_id"):
        return None
    library = None if knowledge is None else knowledge.library
    current = None if library is None else library.versions.get(current_id)
    if not isinstance(current, dict):
        return None
    current_flag = current.get("text_stored")
    cited_flag = cited.get("text_stored")
    if not isinstance(current_flag, bool) or not isinstance(cited_flag, bool):
        return None
    if current_flag == cited_flag:
        return None
    return current_flag


def _current_text_stored_line(row) -> str:
    if not isinstance(row, dict):
        return ""
    flag = row.get("current_text_stored")
    if flag is True:
        return " — texte de la version courante stocké"
    if flag is False:
        return " — texte de la version courante non stocké"
    return ""


def _document_language(document) -> str:
    if not isinstance(document, dict):
        return ""
    return _present_text(document.get("language"))


def _document_language_line(row, refusal) -> str:
    text = _present_text(row.get("language") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — langue du document {escape(text)}"


def _passage_language(knowledge: CoreKnowledge, row: dict) -> str:
    if not isinstance(row, dict) or row.get("evidence_kind") != "passage":
        return ""
    library = None if knowledge is None else knowledge.library
    passage = None if library is None else library.passages.get(row.get("target_id"))
    if not isinstance(passage, dict):
        return ""
    language = _present_text(passage.get("language"))
    if not language or language == _document_language(_document(knowledge, row)):
        return ""
    return language


def _passage_language_line(row, refusal) -> str:
    text = _present_text(row.get("passage_language") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — langue du passage {escape(text)}"


def _doc_type(document) -> str:
    if not isinstance(document, dict):
        return ""
    return _present_text(document.get("doc_type"))


def _doc_type_line(row, refusal) -> str:
    text = _present_text(row.get("doc_type") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — type de document {escape(text)}"


def _organization(document) -> str:
    if not isinstance(document, dict):
        return ""
    return _present_text(document.get("organization"))


def _organization_line(row, refusal) -> str:
    text = _present_text(row.get("organization") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — organisation « {escape(text)} »"


def _abstract(document) -> str:
    if not isinstance(document, dict):
        return ""
    return _present_text(document.get("abstract"))


def _abstract_line(row, refusal) -> str:
    text = _present_text(row.get("abstract") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — résumé « {escape(text)} »"


def _domain_tags(document) -> list:
    if not isinstance(document, dict):
        return []
    raw = document.get("domain_tags")
    if not isinstance(raw, list):
        return []
    return [text for text in (_present_text(item) for item in raw) if text]


def _domain_line(row, refusal) -> str:
    raw = row.get("domain_tags") if isinstance(row, dict) else None
    if not isinstance(raw, list):
        return ""
    parts = []
    for item in raw:
        text = _present_text(item)
        if not text:
            continue
        if any(character.isdigit() for character in text):
            raise AssetError(PRECONDITION_FAILED, refusal)
        parts.append(escape(text))
    if not parts:
        return ""
    return " — domaine « " + " » ; « ".join(parts) + " »"


def _text_withheld(document) -> bool:
    return isinstance(document, dict) and document.get("text_stored") is False


def _withheld_line(row) -> str:
    if not isinstance(row, dict) or row.get("text_stored") is not False:
        return ""
    return " — texte du document non stocké"


def _version_text_stored(knowledge: CoreKnowledge, row: dict):
    version = _cited_library_version(knowledge, row)
    document = _document(knowledge, row)
    if not isinstance(version, dict) or not isinstance(document, dict):
        return None
    version_flag = version.get("text_stored")
    document_flag = document.get("text_stored")
    if not isinstance(version_flag, bool) or not isinstance(document_flag, bool):
        return None
    if version_flag == document_flag:
        return None
    return version_flag


def _version_text_line(row) -> str:
    if not isinstance(row, dict):
        return ""
    flag = row.get("version_text_stored")
    if flag is True:
        return " — texte de la version stocké"
    if flag is False:
        return " — texte de la version non stocké"
    return ""


def _license_class(document) -> str:
    if not isinstance(document, dict):
        return ""
    status = document.get("license_class")
    if not isinstance(status, str):
        return ""
    text = status.strip()
    if not text or text == "libre":
        return ""
    return text


def _license_line(row, refusal) -> str:
    text = _present_text(row.get("license_class") if isinstance(row, dict) else None)
    if not text or text == "libre":
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — licence {escape(text)}"


def _verification_status(document) -> str:
    if not isinstance(document, dict):
        return ""
    status = document.get("verification_status")
    if not isinstance(status, str):
        return ""
    text = status.strip()
    if not text or text == "importe_non_verifie":
        return ""
    return text


def _verification_line(row, refusal) -> str:
    text = _present_text(row.get("verification_status") if isinstance(row, dict) else None)
    if not text or text == "importe_non_verifie":
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — vérification {escape(text)}"


def _source_tier(knowledge: CoreKnowledge, row: dict):
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return None
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return None
    tier = record.get("tier")
    if isinstance(tier, bool) or not isinstance(tier, int):
        return None
    return tier


def _source_license(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    text = _present_text(record.get("license_class"))
    if not text or text == "libre":
        return ""
    return text


def _source_name(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("name"))


def _source_name_line(row, refusal) -> str:
    text = _present_text(row.get("source_name") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — nom {escape(text)}"


def _source_kind(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("provider_kind"))


def _source_kind_line(row, refusal) -> str:
    text = _present_text(row.get("provider_kind") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — fournisseur {escape(text)}"


def _access_method(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("access_method"))


def _access_method_line(row, refusal) -> str:
    text = _present_text(row.get("access_method") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — accès {escape(text)}"


def _base_url(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("base_url"))


def _base_url_line(row) -> str:
    text = _present_text(row.get("base_url") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — adresse {escape(text)}"


def _auth_required(knowledge: CoreKnowledge, row: dict) -> bool:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return False
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return False
    return record.get("auth_required") is True


def _auth_required_line(row) -> str:
    if not isinstance(row, dict) or row.get("auth_required") is not True:
        return ""
    return " — authentification requise"


def _terms_url(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("terms_url"))


def _terms_url_line(row) -> str:
    text = _present_text(row.get("terms_url") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — conditions {escape(text)}"


def _terms_checked_on(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("terms_checked_on"))


def _terms_checked_line(row) -> str:
    text = _present_text(row.get("terms_checked_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — conditions vérifiées le {escape(text)}"


def _health_status(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("health_status"))


def _health_line(row, refusal) -> str:
    text = _present_text(row.get("health_status") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — santé {escape(text)}"


def _last_success_at(knowledge: CoreKnowledge, row: dict) -> str:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return ""
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return ""
    return _present_text(record.get("last_success_at"))


def _last_success_line(row) -> str:
    text = _present_text(row.get("last_success_at") if isinstance(row, dict) else None)
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f" — dernier succès le {escape(text)}"


def _is_test_source(knowledge: CoreKnowledge, row: dict) -> bool:
    source_id = row.get("source_id") if isinstance(row, dict) else None
    if not isinstance(source_id, str) or not source_id.strip():
        return False
    governance = getattr(knowledge, "governance", None)
    sources = getattr(governance, "sources", None)
    record = sources.get(source_id) if isinstance(sources, dict) else None
    if not isinstance(record, dict):
        return False
    return record.get("is_test") is True


def _test_source_line(row) -> str:
    if not isinstance(row, dict) or row.get("is_test") is not True:
        return ""
    return " — source de test"


def _retraction_status(document) -> str:
    if not isinstance(document, dict):
        return ""
    status = document.get("retraction_status")
    if not isinstance(status, str):
        return ""
    text = status.strip()
    if not text or text == "aucune_alerte":
        return ""
    return text


def _retraction_line(row, refusal) -> str:
    text = _present_text(row.get("retraction_status") if isinstance(row, dict) else None)
    if not text or text == "aucune_alerte":
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — alerte {escape(text)}"


def _relation_note(row, refusal) -> str:
    text = _present_text(row.get("note") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — note « {escape(text)} »"


def _stored_decision(knowledge: CoreKnowledge, item: dict) -> str:
    review = knowledge.reviews.get(item.get("current_review_id") or "")
    if review is None:
        return ""
    return _present_text(review.get("decision"))


def _stored_decided_at(knowledge: CoreKnowledge, item: dict) -> str:
    review = knowledge.reviews.get(item.get("current_review_id") or "")
    if review is None:
        return ""
    return _present_text(review.get("decided_at"))


def _decided_line(value) -> str:
    text = _present_text(value)
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f"<p>Décision écrite : {escape(text)}.</p>"


def _stored_checklist(knowledge: CoreKnowledge, item: dict) -> dict:
    review = knowledge.reviews.get(item.get("current_review_id") or "")
    raw = None if review is None else review.get("checklist")
    if not isinstance(raw, dict) or any(not isinstance(raw.get(key), bool) for key in CHECKLIST_KEYS):
        return {key: False for key in CHECKLIST_KEYS}
    return {key: raw[key] for key in CHECKLIST_KEYS}


def _cited_checklist(review) -> dict:
    raw = None if not isinstance(review, dict) else review.get("cited_checklist")
    if not isinstance(raw, dict) or any(not isinstance(raw.get(key), bool) for key in CHECKLIST_KEYS):
        return {key: False for key in CHECKLIST_KEYS}
    return {key: raw[key] for key in CHECKLIST_KEYS}


def _stored_dissent(knowledge: CoreKnowledge, item: dict) -> str:
    review = knowledge.reviews.get(item.get("current_review_id") or "")
    if review is None:
        return ""
    return _present_text(review.get("dissent"))


def _decision_line(label, text, refusal) -> str:
    value = _present_text(text)
    if not value:
        return ""
    if any(character.isdigit() for character in value):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not value.endswith("."):
        value += "."
    return f"<p>{escape(label)} : {escape(value)}</p>"


def _source_update(row):
    if not isinstance(row, dict) or not row:
        return None
    return {
        "document_id": row.get("document_id"),
        "evidence_version": row.get("evidence_version"),
        "current_version": row.get("current_version"),
    }


def _source_update_line(row) -> str:
    if not isinstance(row, dict) or not row:
        return ""
    return (
        "<p>Source plus récente : version citée "
        f"{escape(str(row.get('evidence_version')))}, version courante "
        f"{escape(str(row.get('current_version')))}.</p>"
    )


def _created_line(value) -> str:
    if not value:
        return "<p>Version écrite : absente.</p>"
    text = str(value)
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f"<p>Version écrite : {escape(text)}.</p>"


def _native_title_line(flag) -> str:
    if flag is not False:
        return ""
    return "<p>Le titre anglais n'est pas une traduction.</p>"


def _stale_line(flag) -> str:
    if flag is not True:
        return ""
    return "<p>Traduction anglaise périmée.</p>"


def _divergence_rows(rows) -> list:
    normalized = []
    for row in rows or []:
        if not isinstance(row, dict):
            continue
        normalized.append(
            {
                "divergence_id": row.get("divergence_id"),
                "relation_id": row.get("relation_id"),
                "from_id": row.get("from_id"),
                "to_id": row.get("to_id"),
            }
        )
    normalized.sort(
        key=lambda row: (
            str(row.get("relation_id")),
            str(row.get("from_id")),
            str(row.get("to_id")),
        )
    )
    return normalized


def _divergence_lines(rows) -> str:
    if not rows:
        return ""
    items = []
    for row in rows:
        items.append(
            "<li>"
            f"relation {escape(str(row.get('relation_id')))} "
            f"de {escape(str(row.get('from_id')))} "
            f"vers {escape(str(row.get('to_id')))}</li>"
        )
    return "<h3>Divergences</h3><ul>" + "".join(items) + "</ul>"


def _uncertainty_line(text) -> str:
    value = _present_text(text)
    if not value:
        return ""
    if any(character.isdigit() for character in value):
        raise AssetError(PRECONDITION_FAILED, "un chiffre est entré dans l'écran de revue")
    if not value.endswith("."):
        value += "."
    return f"<p>Incertitudes : {escape(value)}</p>"


def _impact_line(packet: dict) -> str:
    if "impact" not in packet:
        return ""
    rows = packet.get("impact") or []
    text = ", ".join(str(key) for key in rows) if rows else "aucun"
    if not text.endswith("."):
        text += "."
    return f"<p>Impact : {escape(text)}</p>"


def _present_text(value) -> str:
    if not isinstance(value, str):
        return ""
    return value.strip()


def _reason_line(reason) -> str:
    text = _present_text(reason)
    if not text:
        return ""
    if not text.endswith("."):
        text += "."
    return f"<p>Motif : {escape(text)}</p>"


def _present_scope(scope) -> dict:
    if not isinstance(scope, dict):
        return {}
    return {
        str(key): value
        for key, value in scope.items()
        if value not in (None, "")
    }


def _scope_line(scope) -> str:
    present = _present_scope(scope)
    if not present:
        return ""
    text = ", ".join(f"{key}={present[key]}" for key in sorted(present))
    return f"<p>Portée : {escape(text)}.</p>"


def _declared_cases(version: dict) -> list:
    payload = version.get("type_payload") or {}
    rows = []
    for entry in payload.get("golden_tests") or []:
        if isinstance(entry, dict) and isinstance(entry.get("path"), str):
            rows.append(entry["path"])
    return rows


def _published_on(knowledge: CoreKnowledge, row: dict):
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


def _document_published_on(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    if not isinstance(document, dict):
        return ""
    first = _present_text(document.get("published_on"))
    if not first:
        return ""
    cited = _present_text(_published_on(knowledge, row))
    if first == cited:
        return ""
    return first


def _document_published_line(row) -> str:
    text = _present_text(row.get("document_published_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — première publication le {escape(text)}"


def _document_collected_on(knowledge: CoreKnowledge, row: dict) -> str:
    document = _document(knowledge, row)
    if not isinstance(document, dict):
        return ""
    first = _present_text(document.get("collected_on"))
    if not first:
        return ""
    if first == _collected_on(knowledge, row):
        return ""
    return first


def _document_collected_line(row) -> str:
    text = _present_text(row.get("document_collected_on") if isinstance(row, dict) else None)
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        text = format_paris(moment)
    except ValueError:
        pass
    return f" — première collecte le {escape(text)}"


def _source_gate(knowledge: CoreKnowledge, item: dict, evidence: list) -> dict:
    supporting = [row for row in evidence if row.get("role") in SUPPORTING_ROLES]
    sources = sorted({row["source_id"] for row in supporting if row.get("source_id")})
    try:
        knowledge._require_sources(item)
        ready = True
    except AssetError as error:
        if error.code != INSUFFICIENT_DATA:
            raise
        ready = False
    return {"sources": sources, "kc06_ready": ready}


def _contrary_lines(evidence: list) -> str:
    rows = [row for row in evidence if row.get("role") == "contredit"]
    if not rows:
        return ""
    items = "".join(_proof_line(row) for row in rows)
    return f"<h3>Preuves contraires</h3><ul>{items}</ul>"


def _relation_status_line(row, refusal) -> str:
    text = _present_text(row.get("status") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — statut {escape(text)}"


def _linked_level(own: dict, other: dict) -> str:
    if not isinstance(other, dict) or "validation_level" not in other:
        return ""
    level = other.get("validation_level")
    if level is None or level == "":
        return ""
    if not isinstance(level, str):
        raise AssetError(PRECONDITION_FAILED, "niveau lié illisible")
    text = level.strip()
    if not text or text == _present_text(own.get("validation_level") if isinstance(own, dict) else None):
        return ""
    return text


def _linked_level_line(row, refusal) -> str:
    text = _present_text(row.get("linked_level") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — niveau-lié {escape(text)}"


def _linked_expiry(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return ""
    return _calendar_date(version.get("expires_on"), "échéance liée illisible")


def _linked_expiry_line(row) -> str:
    text = _calendar_date(
        row.get("linked_expires_on") if isinstance(row, dict) else None,
        "échéance liée illisible",
    )
    if not text:
        return ""
    return f" — échéance-liée {escape(text)}"


def _linked_verified_on(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return ""
    return _calendar_date(version.get("last_verified_on"), "vérification liée illisible")


def _linked_verified_line(row) -> str:
    text = _calendar_date(
        row.get("linked_verified_on") if isinstance(row, dict) else None,
        "vérification liée illisible",
    )
    if not text:
        return ""
    return f" — vérification-liée {escape(text)}"


def _linked_translation_stale(knowledge: CoreKnowledge, other: dict) -> bool:
    if not isinstance(other, dict):
        return False
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "translation_stale" not in version:
        return False
    flag = version.get("translation_stale")
    if flag is False or flag is None:
        return False
    if flag is True:
        return True
    raise AssetError(PRECONDITION_FAILED, "état de traduction illisible")


def _linked_translation_line(row) -> str:
    if not isinstance(row, dict) or row.get("linked_translation_stale") is not True:
        return ""
    return " — traduction liée périmée"


def _linked_native_title(knowledge: CoreKnowledge, other: dict) -> bool:
    if not isinstance(other, dict):
        return False
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "title_en_is_translation" not in version:
        return False
    flag = version.get("title_en_is_translation")
    if flag is True or flag is None:
        return False
    if flag is False:
        return True
    raise AssetError(PRECONDITION_FAILED, "état de titre illisible")


def _linked_native_title_line(row) -> str:
    if not isinstance(row, dict) or row.get("linked_native_title") is not True:
        return ""
    return " — titre-anglais-lié d'origine"


def _linked_reason(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return ""
    return _present_text(version.get("change_reason"))


def _linked_reason_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_change_reason") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — motif-lié « {escape(text)} »"


def _linked_language(knowledge: CoreKnowledge, own: dict, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "canonical_language" not in version:
        return ""
    language = version.get("canonical_language")
    if language is None or language == "":
        return ""
    if not isinstance(language, str):
        raise AssetError(PRECONDITION_FAILED, "langue liée illisible")
    text = language.strip()
    if not text:
        return ""
    own_version = (
        knowledge.versions.get(own.get("current_version_id")) if isinstance(own, dict) else None
    )
    own_language = ""
    if isinstance(own_version, dict):
        own_language = _present_text(own_version.get("canonical_language"))
    if text == own_language:
        return ""
    return text


def _linked_language_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_language") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — langue-liée {escape(text)}"


def _linked_scope(knowledge: CoreKnowledge, other: dict) -> dict:
    if not isinstance(other, dict):
        return {}
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return {}
    return _present_scope(version.get("scope"))


def _linked_scope_line(row, refusal: str) -> str:
    present = _present_scope(row.get("linked_scope") if isinstance(row, dict) else None)
    if not present:
        return ""
    text = ", ".join(f"{key}={present[key]}" for key in sorted(present))
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — portée-liée {escape(text)}."


def _linked_uncertainty(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return ""
    return _present_text(version.get("uncertainties"))


def _linked_uncertainty_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_uncertainties") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — incertitude-liée « {escape(text)} »"


def _linked_impact(knowledge: CoreKnowledge, other: dict):
    if not isinstance(other, dict):
        return None
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "impact" not in version:
        return None
    raw = version.get("impact")
    if raw is None:
        return []
    if not isinstance(raw, list):
        raise AssetError(PRECONDITION_FAILED, "impact lié illisible")
    return sorted(str(key) for key in raw)


def _linked_impact_line(row) -> str:
    if not isinstance(row, dict) or "linked_impact" not in row:
        return ""
    rows = row.get("linked_impact")
    if rows is None:
        rows = []
    if not isinstance(rows, list):
        raise AssetError(PRECONDITION_FAILED, "impact lié illisible")
    text = ", ".join(str(key) for key in rows) if rows else "aucun"
    return f" — impact-lié {escape(text)}."


def _linked_review_note(other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    return _present_text(other.get("review_note"))


def _linked_review_note_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_review_note") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — note-revue-liée « {escape(text)} »"


def _linked_limits(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return ""
    return _present_text(version.get("limits"))


def _linked_limits_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_limits") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — limites-liées « {escape(text)} »"


def _linked_nature(own: dict, other: dict) -> str:
    if not isinstance(other, dict) or "nature" not in other:
        return ""
    nature = other.get("nature")
    if nature is None or nature == "":
        return ""
    if not isinstance(nature, str):
        raise AssetError(PRECONDITION_FAILED, "nature liée illisible")
    text = nature.strip()
    if not text or text == _present_text(own.get("nature") if isinstance(own, dict) else None):
        return ""
    return text


def _linked_nature_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_nature") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — nature-liée {escape(text)}"


def _linked_item_type(own: dict, other: dict) -> str:
    if not isinstance(other, dict) or "item_type" not in other:
        return ""
    kind = other.get("item_type")
    if kind is None or kind == "":
        return ""
    if not isinstance(kind, str):
        raise AssetError(PRECONDITION_FAILED, "type lié illisible")
    text = kind.strip()
    if not text or text == _present_text(own.get("item_type") if isinstance(own, dict) else None):
        return ""
    return text


def _linked_item_type_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_item_type") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — type-lié {escape(text)}"


def _linked_proposer(knowledge: CoreKnowledge, own: dict, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "created_by" not in version:
        return ""
    actor = version.get("created_by")
    if actor is None or actor == "":
        return ""
    if not isinstance(actor, str):
        raise AssetError(PRECONDITION_FAILED, "proposant lié illisible")
    text = actor.strip()
    if not text:
        return ""
    own_version = (
        knowledge.versions.get(own.get("current_version_id")) if isinstance(own, dict) else None
    )
    own_actor = ""
    if isinstance(own_version, dict) and isinstance(own_version.get("created_by"), str):
        own_actor = own_version.get("created_by").strip()
    if text == own_actor:
        return ""
    return text


def _linked_proposer_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_proposer") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — proposant-lié {escape(text)}"


def _linked_reviewer(own: dict, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    reviewer = other.get("reviewer")
    if reviewer is None or reviewer == "":
        return ""
    if not isinstance(reviewer, str):
        raise AssetError(PRECONDITION_FAILED, "relecteur lié illisible")
    text = reviewer.strip()
    if not text:
        return ""
    if text == _present_text(own.get("reviewer") if isinstance(own, dict) else None):
        return ""
    return text


def _linked_reviewer_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_reviewer") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — relecteur-lié {escape(text)}"


def _linked_title(knowledge: CoreKnowledge, own: dict, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "title_fr" not in version:
        return ""
    title = version.get("title_fr")
    if title is None or title == "":
        return ""
    if not isinstance(title, str):
        raise AssetError(PRECONDITION_FAILED, "titre lié illisible")
    text = title.strip()
    if not text:
        return ""
    own_version = (
        knowledge.versions.get(own.get("current_version_id")) if isinstance(own, dict) else None
    )
    own_title = ""
    if isinstance(own_version, dict) and isinstance(own_version.get("title_fr"), str):
        own_title = own_version.get("title_fr").strip()
    if text == own_title:
        return ""
    return text


def _linked_title_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_title_fr") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — titre-lié « {escape(text)} »"


def _linked_title_en(knowledge: CoreKnowledge, own: dict, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "title_en" not in version:
        return ""
    title = version.get("title_en")
    if title is None or title == "":
        return ""
    if not isinstance(title, str):
        raise AssetError(PRECONDITION_FAILED, "titre en lié illisible")
    text = title.strip()
    if not text:
        return ""
    own_version = (
        knowledge.versions.get(own.get("current_version_id")) if isinstance(own, dict) else None
    )
    own_title = ""
    if isinstance(own_version, dict) and isinstance(own_version.get("title_en"), str):
        own_title = own_version.get("title_en").strip()
    if text == own_title:
        return ""
    return text


def _linked_title_en_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_title_en") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — titre-en-lié « {escape(text)} »"


def _linked_statement(knowledge: CoreKnowledge, own: dict, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict) or "statement" not in version:
        return ""
    statement = version.get("statement")
    if statement is None or statement == "":
        return ""
    if not isinstance(statement, str):
        raise AssetError(PRECONDITION_FAILED, "énoncé lié illisible")
    text = statement.strip()
    if not text:
        return ""
    own_version = (
        knowledge.versions.get(own.get("current_version_id")) if isinstance(own, dict) else None
    )
    own_statement = ""
    if isinstance(own_version, dict) and isinstance(own_version.get("statement"), str):
        own_statement = own_version.get("statement").strip()
    if text == own_statement:
        return ""
    return text


def _linked_statement_line(row) -> str:
    text = _present_text(row.get("linked_statement") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — énoncé-lié « {escape(text)} »"


def _linked_aliases(other: dict) -> list:
    if not isinstance(other, dict):
        return []
    raw = other.get("aliases")
    if raw is None or raw == {}:
        return []
    if not isinstance(raw, dict):
        raise AssetError(PRECONDITION_FAILED, "alias lié illisible")
    return _alias_rows(raw)


def _linked_alias_line(row, refusal: str) -> str:
    rows = row.get("linked_aliases") if isinstance(row, dict) else None
    if not rows:
        return ""
    if not isinstance(rows, list):
        raise AssetError(PRECONDITION_FAILED, "alias lié illisible")
    parts = []
    for item in rows:
        if not isinstance(item, dict):
            raise AssetError(PRECONDITION_FAILED, "alias lié illisible")
        language = _present_text(item.get("language"))
        kind = _present_text(item.get("kind"))
        alias = _present_text(item.get("alias"))
        if any(character.isdigit() for character in f"{language} {kind} {alias}"):
            raise AssetError(PRECONDITION_FAILED, refusal)
        parts.append(f"{escape(language)} {escape(kind)} « {escape(alias)} »")
    return " — alias-lié " + " ; ".join(parts)


def _linked_created_at(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return ""
    raw = version.get("created_at")
    if raw is None or raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "écriture liée illisible")
    text = raw.strip()
    if not text:
        return ""
    try:
        datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        raise AssetError(PRECONDITION_FAILED, "écriture liée illisible")
    return text


def _linked_created_line(row) -> str:
    raw = row.get("linked_created_at") if isinstance(row, dict) else None
    if raw is None or raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "écriture liée illisible")
    text = raw.strip()
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        raise AssetError(PRECONDITION_FAILED, "écriture liée illisible")
    return f" — écriture-liée {escape(format_paris(moment))}"


def _linked_declared_method(knowledge: CoreKnowledge, other: dict) -> dict:
    if not isinstance(other, dict):
        return {}
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return {}
    payload = version.get("type_payload")
    if payload is None or payload == {}:
        return {}
    if not isinstance(payload, dict):
        raise AssetError(PRECONDITION_FAILED, "méthode liée illisible")
    for key in ("method_id", "method_version"):
        value = payload.get(key)
        if value is not None and not isinstance(value, str):
            raise AssetError(PRECONDITION_FAILED, "méthode liée illisible")
    return _declared_method(version)


def _linked_declared_method_line(row) -> str:
    binding = row.get("linked_declared_method") if isinstance(row, dict) else None
    if not binding:
        return ""
    if not isinstance(binding, dict):
        raise AssetError(PRECONDITION_FAILED, "méthode liée illisible")
    method_id = _present_text(binding.get("method_id"))
    method_version = _present_text(binding.get("method_version"))
    parts = [part for part in (method_id, method_version) if part]
    if not parts:
        return ""
    return " — méthode-liée " + escape(" ".join(parts))


def _linked_source_gate(knowledge: CoreKnowledge, other: dict) -> dict:
    if not isinstance(other, dict):
        return {}
    version_id = other.get("current_version_id")
    evidence = [
        row
        for row in knowledge.evidence.values()
        if isinstance(row, dict) and row.get("version_id") == version_id
    ]
    return _source_gate(knowledge, other, evidence)


def _linked_source_gate_line(row) -> str:
    gate = row.get("linked_source_gate") if isinstance(row, dict) else None
    if not gate:
        return ""
    if not isinstance(gate, dict):
        raise AssetError(PRECONDITION_FAILED, "seuil lié illisible")
    sources = gate.get("sources")
    ready = gate.get("kc06_ready")
    if not isinstance(sources, list) or not isinstance(ready, bool):
        raise AssetError(PRECONDITION_FAILED, "seuil lié illisible")
    labels = []
    for source in sources:
        if not isinstance(source, str) or not source.strip():
            raise AssetError(PRECONDITION_FAILED, "seuil lié illisible")
        labels.append(source.strip())
    shown = ", ".join(labels) if labels else "aucune"
    state = "atteint" if ready else "non atteint"
    return f" — seuil-lié {escape(shown)} {state}"


def _linked_declared_cases(knowledge: CoreKnowledge, other: dict) -> list:
    if not isinstance(other, dict):
        return []
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return []
    payload = version.get("type_payload")
    if payload is None or payload == {}:
        return []
    if not isinstance(payload, dict):
        raise AssetError(PRECONDITION_FAILED, "cas lié illisible")
    raw = payload.get("golden_tests")
    if raw is None or raw == []:
        return []
    if not isinstance(raw, list):
        raise AssetError(PRECONDITION_FAILED, "cas lié illisible")
    rows = []
    for entry in raw:
        if not isinstance(entry, dict):
            raise AssetError(PRECONDITION_FAILED, "cas lié illisible")
        path = entry.get("path")
        if path is None or path == "":
            continue
        if not isinstance(path, str):
            raise AssetError(PRECONDITION_FAILED, "cas lié illisible")
        text = path.strip()
        if text:
            rows.append(text)
    return rows


def _linked_declared_cases_line(row) -> str:
    rows = row.get("linked_declared_cases") if isinstance(row, dict) else None
    if not rows:
        return ""
    if not isinstance(rows, list):
        raise AssetError(PRECONDITION_FAILED, "cas lié illisible")
    parts = []
    for item in rows:
        if not isinstance(item, str) or not item.strip():
            raise AssetError(PRECONDITION_FAILED, "cas lié illisible")
        parts.append(escape(item.strip()))
    return " — cas-liés " + " ; ".join(parts)


def _linked_controls(knowledge: CoreKnowledge, other: dict) -> list:
    if not isinstance(other, dict):
        return []
    version = knowledge.versions.get(other.get("current_version_id"))
    if not isinstance(version, dict):
        return []
    payload = version.get("type_payload")
    if payload is None or payload == {}:
        return []
    if not isinstance(payload, dict):
        raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
    raw = payload.get("golden_tests")
    if raw is not None and raw != [] and not isinstance(raw, list):
        raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
    for entry in raw or []:
        if not isinstance(entry, dict):
            raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
        for key in ("path", "hash"):
            value = entry.get(key)
            if value is not None and not isinstance(value, str):
                raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
    differential = payload.get("differential")
    if differential is not None and differential != {} and not isinstance(differential, dict):
        raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
    if isinstance(differential, dict):
        for key in ("path", "hash"):
            value = differential.get(key)
            if value is not None and not isinstance(value, str):
                raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
    return _controls(version)


def _linked_controls_line(row) -> str:
    rows = row.get("linked_controls") if isinstance(row, dict) else None
    if not rows:
        return ""
    if not isinstance(rows, list):
        raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
    parts = []
    for item in rows:
        if not isinstance(item, dict):
            raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
        kind = _present_text(item.get("kind"))
        path = _present_text(item.get("path"))
        digest = _present_text(item.get("hash"))
        if not kind or not path or not digest:
            raise AssetError(PRECONDITION_FAILED, "contrôle lié illisible")
        parts.append(f"{escape(kind)} {escape(path)} {escape(digest)}")
    return " — contrôle-lié " + " ; ".join(parts)


def _linked_checklist(knowledge: CoreKnowledge, other: dict) -> list:
    if not isinstance(other, dict):
        return []
    review = knowledge.reviews.get(other.get("current_review_id") or "")
    if not isinstance(review, dict) or "checklist" not in review or review.get("checklist") is None:
        return []
    raw = review.get("checklist")
    if not isinstance(raw, dict):
        raise AssetError(PRECONDITION_FAILED, "liste liée illisible")
    checked = []
    for key in CHECKLIST_KEYS:
        if key not in raw or not isinstance(raw.get(key), bool):
            raise AssetError(PRECONDITION_FAILED, "liste liée illisible")
        if raw[key] is True:
            checked.append(key)
    return checked


def _linked_checklist_line(row, refusal: str) -> str:
    rows = row.get("linked_checklist") if isinstance(row, dict) else None
    if not rows:
        return ""
    if not isinstance(rows, list):
        raise AssetError(PRECONDITION_FAILED, "liste liée illisible")
    parts = []
    for key in rows:
        if not isinstance(key, str) or key not in CHECKLIST_LABELS:
            raise AssetError(PRECONDITION_FAILED, "liste liée illisible")
        parts.append(CHECKLIST_LABELS[key])
    text = " ; ".join(parts)
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return " — liste-liée " + escape(text)


def _linked_divergences(other: dict) -> list:
    if not isinstance(other, dict):
        return []
    raw = other.get("divergences")
    if raw is None or raw == []:
        return []
    if not isinstance(raw, list):
        raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
    for row in raw:
        if not isinstance(row, dict):
            raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
        for key in ("relation_id", "from_id", "to_id"):
            value = row.get(key)
            if not isinstance(value, str) or not value.strip():
                raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
        divergence_id = row.get("divergence_id")
        if divergence_id is not None and not isinstance(divergence_id, str):
            raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
    return _divergence_rows(raw)


def _linked_divergence_line(row) -> str:
    rows = row.get("linked_divergences") if isinstance(row, dict) else None
    if not rows:
        return ""
    if not isinstance(rows, list):
        raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
    parts = []
    for item in rows:
        if not isinstance(item, dict):
            raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
        relation = _present_text(item.get("relation_id"))
        origin = _present_text(item.get("from_id"))
        target = _present_text(item.get("to_id"))
        if not relation or not origin or not target:
            raise AssetError(PRECONDITION_FAILED, "divergence liée illisible")
        parts.append(
            f"relation {escape(relation)} de {escape(origin)} vers {escape(target)}"
        )
    return " — divergence-liée " + " ; ".join(parts)


def _linked_source_update(other: dict) -> dict:
    if not isinstance(other, dict):
        return {}
    raw = other.get("source_updated")
    if raw is None or raw == {}:
        return {}
    if not isinstance(raw, dict):
        raise AssetError(PRECONDITION_FAILED, "source liée illisible")
    update = {}
    for key in ("document_id", "evidence_version", "current_version"):
        value = raw.get(key)
        if value is None or value == "":
            continue
        if not isinstance(value, str) or not value.strip():
            raise AssetError(PRECONDITION_FAILED, "source liée illisible")
        update[key] = value.strip()
    if "evidence_version" not in update or "current_version" not in update:
        raise AssetError(PRECONDITION_FAILED, "source liée illisible")
    return update


def _linked_source_update_line(row) -> str:
    update = row.get("linked_source_updated") if isinstance(row, dict) else None
    if not update:
        return ""
    if not isinstance(update, dict):
        raise AssetError(PRECONDITION_FAILED, "source liée illisible")
    cited = _present_text(update.get("evidence_version"))
    current = _present_text(update.get("current_version"))
    if not cited or not current:
        raise AssetError(PRECONDITION_FAILED, "source liée illisible")
    return (
        f" — source-liée version citée {escape(cited)}, "
        f"version courante {escape(current)}"
    )


def _linked_contest_reason(other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    raw = other.get("contest_reason")
    if raw is None or raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "contestation liée illisible")
    return raw.strip()


def _linked_contest_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_contest_reason") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — contestation-liée « {escape(text)} »"


def _linked_deprecation_reason(other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    raw = other.get("deprecation_reason")
    if raw is None or raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "dépréciation liée illisible")
    return raw.strip()


def _linked_deprecation_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_deprecation_reason") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — dépréciation-liée « {escape(text)} »"


def _linked_replacement(other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    raw = other.get("replacement")
    if raw is None or raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "remplaçant lié illisible")
    return raw.strip()


def _linked_replacement_line(row) -> str:
    text = _present_text(row.get("linked_replacement") if isinstance(row, dict) else None)
    if not text:
        return ""
    return f" — remplaçant-lié {escape(text)}"


def _linked_dissent(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    review_id = other.get("current_review_id")
    if not review_id:
        return ""
    review = knowledge.reviews.get(review_id)
    if review is None:
        return ""
    if not isinstance(review, dict):
        raise AssetError(PRECONDITION_FAILED, "avis lié illisible")
    if "dissent" not in review or review.get("dissent") is None:
        return ""
    raw = review.get("dissent")
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "avis lié illisible")
    return raw.strip()


def _linked_dissent_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_dissent") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    if not text.endswith("."):
        text += "."
    return f" — avis-lié « {escape(text)} »"


def _linked_decided_at(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    review_id = other.get("current_review_id")
    if not review_id:
        return ""
    review = knowledge.reviews.get(review_id)
    if review is None:
        return ""
    if not isinstance(review, dict):
        raise AssetError(PRECONDITION_FAILED, "décision liée illisible")
    if "decided_at" not in review or review.get("decided_at") is None:
        return ""
    raw = review.get("decided_at")
    if raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "décision liée illisible")
    text = raw.strip()
    if not text:
        return ""
    try:
        datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        raise AssetError(PRECONDITION_FAILED, "décision liée illisible")
    return text


def _linked_decided_line(row) -> str:
    raw = row.get("linked_decided_at") if isinstance(row, dict) else None
    if raw is None or raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "décision liée illisible")
    text = raw.strip()
    if not text:
        return ""
    try:
        moment = datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        raise AssetError(PRECONDITION_FAILED, "décision liée illisible")
    return f" — décision-liée {escape(format_paris(moment))}"


def _linked_decision(knowledge: CoreKnowledge, other: dict) -> str:
    if not isinstance(other, dict):
        return ""
    review_id = other.get("current_review_id")
    if not review_id:
        return ""
    review = knowledge.reviews.get(review_id)
    if review is None:
        return ""
    if not isinstance(review, dict):
        raise AssetError(PRECONDITION_FAILED, "choix lié illisible")
    if "decision" not in review or review.get("decision") is None:
        return ""
    raw = review.get("decision")
    if raw == "":
        return ""
    if not isinstance(raw, str):
        raise AssetError(PRECONDITION_FAILED, "choix lié illisible")
    return raw.strip()


def _linked_decision_line(row, refusal: str) -> str:
    text = _present_text(row.get("linked_decision") if isinstance(row, dict) else None)
    if not text:
        return ""
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, refusal)
    return f" — choix-lié {escape(text)}"


def _relation_line(row: dict) -> str:
    state = ""
    if "resolved" in row:
        state = " — dépendance résolue" if row["resolved"] else " — dépendance non résolue"
    version = f" — {escape(str(row['version']))}" if row.get("version") else ""
    return (
        "<li>"
        f"{escape(row['relation'])} {escape(row['direction'])} "
        f"{escape(row['other'])}{version}{state}"
        f"{_relation_status_line(row, _SCREEN_DIGIT)}"
        f"{_linked_level_line(row, _SCREEN_DIGIT)}"
        f"{_linked_expiry_line(row)}"
        f"{_linked_verified_line(row)}"
        f"{_linked_translation_line(row)}"
        f"{_linked_native_title_line(row)}"
        f"{_linked_reason_line(row, _SCREEN_DIGIT)}"
        f"{_linked_language_line(row, _SCREEN_DIGIT)}"
        f"{_linked_scope_line(row, _SCREEN_DIGIT)}"
        f"{_linked_uncertainty_line(row, _SCREEN_DIGIT)}"
        f"{_linked_impact_line(row)}"
        f"{_linked_review_note_line(row, _SCREEN_DIGIT)}"
        f"{_linked_limits_line(row, _SCREEN_DIGIT)}"
        f"{_linked_nature_line(row, _SCREEN_DIGIT)}"
        f"{_linked_item_type_line(row, _SCREEN_DIGIT)}"
        f"{_linked_proposer_line(row, _SCREEN_DIGIT)}"
        f"{_linked_reviewer_line(row, _SCREEN_DIGIT)}"
        f"{_linked_title_line(row, _SCREEN_DIGIT)}"
        f"{_linked_title_en_line(row, _SCREEN_DIGIT)}"
        f"{_linked_statement_line(row)}"
        f"{_linked_alias_line(row, _SCREEN_DIGIT)}"
        f"{_linked_created_line(row)}"
        f"{_linked_declared_method_line(row)}"
        f"{_linked_source_gate_line(row)}"
        f"{_linked_declared_cases_line(row)}"
        f"{_linked_controls_line(row)}"
        f"{_linked_checklist_line(row, _SCREEN_DIGIT)}"
        f"{_linked_divergence_line(row)}"
        f"{_linked_source_update_line(row)}"
        f"{_linked_contest_line(row, _SCREEN_DIGIT)}"
        f"{_linked_deprecation_line(row, _SCREEN_DIGIT)}"
        f"{_linked_replacement_line(row)}"
        f"{_linked_dissent_line(row, _SCREEN_DIGIT)}"
        f"{_linked_decided_line(row)}"
        f"{_linked_decision_line(row, _SCREEN_DIGIT)}"
        f"{_relation_note(row, _SCREEN_DIGIT)}</li>"
    )


def _relations(knowledge: CoreKnowledge, item_id: str) -> list:
    rows = []
    for row in knowledge.relations.values():
        if row["from_item"] == item_id:
            record = {"relation": row["relation"], "direction": "vers", "other": row["to_item"]}
            target = knowledge.items[row["to_item"]]
            record["version"] = knowledge.versions[target["current_version_id"]]["version_label"]
            status = _present_text(target.get("status"))
            if status:
                record["status"] = status
            linked = _linked_level(knowledge.items[item_id], target)
            if linked:
                record["linked_level"] = linked
            expiry = _linked_expiry(knowledge, target)
            if expiry:
                record["linked_expires_on"] = expiry
            verified = _linked_verified_on(knowledge, target)
            if verified:
                record["linked_verified_on"] = verified
            if _linked_translation_stale(knowledge, target):
                record["linked_translation_stale"] = True
            if _linked_native_title(knowledge, target):
                record["linked_native_title"] = True
            reason = _linked_reason(knowledge, target)
            if reason:
                record["linked_change_reason"] = reason
            language = _linked_language(knowledge, knowledge.items[item_id], target)
            if language:
                record["linked_language"] = language
            scope = _linked_scope(knowledge, target)
            if scope:
                record["linked_scope"] = scope
            uncertainty = _linked_uncertainty(knowledge, target)
            if uncertainty:
                record["linked_uncertainties"] = uncertainty
            impact = _linked_impact(knowledge, target)
            if impact is not None:
                record["linked_impact"] = impact
            review_note = _linked_review_note(target)
            if review_note:
                record["linked_review_note"] = review_note
            limits = _linked_limits(knowledge, target)
            if limits:
                record["linked_limits"] = limits
            nature = _linked_nature(knowledge.items[item_id], target)
            if nature:
                record["linked_nature"] = nature
            kind = _linked_item_type(knowledge.items[item_id], target)
            if kind:
                record["linked_item_type"] = kind
            proposer = _linked_proposer(knowledge, knowledge.items[item_id], target)
            if proposer:
                record["linked_proposer"] = proposer
            reviewer = _linked_reviewer(knowledge.items[item_id], target)
            if reviewer:
                record["linked_reviewer"] = reviewer
            title = _linked_title(knowledge, knowledge.items[item_id], target)
            if title:
                record["linked_title_fr"] = title
            title_en = _linked_title_en(knowledge, knowledge.items[item_id], target)
            if title_en:
                record["linked_title_en"] = title_en
            statement = _linked_statement(knowledge, knowledge.items[item_id], target)
            if statement:
                record["linked_statement"] = statement
            aliases = _linked_aliases(target)
            if aliases:
                record["linked_aliases"] = aliases
            created = _linked_created_at(knowledge, target)
            if created:
                record["linked_created_at"] = created
            declared = _linked_declared_method(knowledge, target)
            if declared:
                record["linked_declared_method"] = declared
            gate = _linked_source_gate(knowledge, target)
            if gate:
                record["linked_source_gate"] = gate
            cases = _linked_declared_cases(knowledge, target)
            if cases:
                record["linked_declared_cases"] = cases
            controls = _linked_controls(knowledge, target)
            if controls:
                record["linked_controls"] = controls
            checklist = _linked_checklist(knowledge, target)
            if checklist:
                record["linked_checklist"] = checklist
            divergences = _linked_divergences(target)
            if divergences:
                record["linked_divergences"] = divergences
            updated = _linked_source_update(target)
            if updated:
                record["linked_source_updated"] = updated
            contest = _linked_contest_reason(target)
            if contest:
                record["linked_contest_reason"] = contest
            deprecation = _linked_deprecation_reason(target)
            if deprecation:
                record["linked_deprecation_reason"] = deprecation
            replacement = _linked_replacement(target)
            if replacement:
                record["linked_replacement"] = replacement
            dissent = _linked_dissent(knowledge, target)
            if dissent:
                record["linked_dissent"] = dissent
            decided = _linked_decided_at(knowledge, target)
            if decided:
                record["linked_decided_at"] = decided
            choice = _linked_decision(knowledge, target)
            if choice:
                record["linked_decision"] = choice
            if row["relation"] in DEPENDENCY_RELATIONS:
                record["resolved"] = target["status"] == "validated"
            note = _present_text(row.get("note"))
            if note:
                record["note"] = note
            rows.append(record)
        elif row["to_item"] == item_id:
            source = knowledge.items[row["from_item"]]
            record = {
                "relation": row["relation"],
                "direction": "depuis",
                "other": row["from_item"],
                "version": knowledge.versions[source["current_version_id"]]["version_label"],
            }
            status = _present_text(source.get("status"))
            if status:
                record["status"] = status
            linked = _linked_level(knowledge.items[item_id], source)
            if linked:
                record["linked_level"] = linked
            expiry = _linked_expiry(knowledge, source)
            if expiry:
                record["linked_expires_on"] = expiry
            verified = _linked_verified_on(knowledge, source)
            if verified:
                record["linked_verified_on"] = verified
            if _linked_translation_stale(knowledge, source):
                record["linked_translation_stale"] = True
            if _linked_native_title(knowledge, source):
                record["linked_native_title"] = True
            reason = _linked_reason(knowledge, source)
            if reason:
                record["linked_change_reason"] = reason
            language = _linked_language(knowledge, knowledge.items[item_id], source)
            if language:
                record["linked_language"] = language
            scope = _linked_scope(knowledge, source)
            if scope:
                record["linked_scope"] = scope
            uncertainty = _linked_uncertainty(knowledge, source)
            if uncertainty:
                record["linked_uncertainties"] = uncertainty
            impact = _linked_impact(knowledge, source)
            if impact is not None:
                record["linked_impact"] = impact
            review_note = _linked_review_note(source)
            if review_note:
                record["linked_review_note"] = review_note
            limits = _linked_limits(knowledge, source)
            if limits:
                record["linked_limits"] = limits
            nature = _linked_nature(knowledge.items[item_id], source)
            if nature:
                record["linked_nature"] = nature
            kind = _linked_item_type(knowledge.items[item_id], source)
            if kind:
                record["linked_item_type"] = kind
            proposer = _linked_proposer(knowledge, knowledge.items[item_id], source)
            if proposer:
                record["linked_proposer"] = proposer
            reviewer = _linked_reviewer(knowledge.items[item_id], source)
            if reviewer:
                record["linked_reviewer"] = reviewer
            title = _linked_title(knowledge, knowledge.items[item_id], source)
            if title:
                record["linked_title_fr"] = title
            title_en = _linked_title_en(knowledge, knowledge.items[item_id], source)
            if title_en:
                record["linked_title_en"] = title_en
            statement = _linked_statement(knowledge, knowledge.items[item_id], source)
            if statement:
                record["linked_statement"] = statement
            aliases = _linked_aliases(source)
            if aliases:
                record["linked_aliases"] = aliases
            created = _linked_created_at(knowledge, source)
            if created:
                record["linked_created_at"] = created
            declared = _linked_declared_method(knowledge, source)
            if declared:
                record["linked_declared_method"] = declared
            gate = _linked_source_gate(knowledge, source)
            if gate:
                record["linked_source_gate"] = gate
            cases = _linked_declared_cases(knowledge, source)
            if cases:
                record["linked_declared_cases"] = cases
            controls = _linked_controls(knowledge, source)
            if controls:
                record["linked_controls"] = controls
            checklist = _linked_checklist(knowledge, source)
            if checklist:
                record["linked_checklist"] = checklist
            divergences = _linked_divergences(source)
            if divergences:
                record["linked_divergences"] = divergences
            updated = _linked_source_update(source)
            if updated:
                record["linked_source_updated"] = updated
            contest = _linked_contest_reason(source)
            if contest:
                record["linked_contest_reason"] = contest
            deprecation = _linked_deprecation_reason(source)
            if deprecation:
                record["linked_deprecation_reason"] = deprecation
            replacement = _linked_replacement(source)
            if replacement:
                record["linked_replacement"] = replacement
            dissent = _linked_dissent(knowledge, source)
            if dissent:
                record["linked_dissent"] = dissent
            decided = _linked_decided_at(knowledge, source)
            if decided:
                record["linked_decided_at"] = decided
            choice = _linked_decision(knowledge, source)
            if choice:
                record["linked_decision"] = choice
            note = _present_text(row.get("note"))
            if note:
                record["note"] = note
            rows.append(record)
    rows.sort(key=lambda item: (item["direction"], item["relation"], item["other"]))
    return rows


def _require_reviewer(actor: str) -> None:
    if actor != "validation" or not can_read(actor, "knowledge"):
        raise AssetError(PRECONDITION_FAILED, "écran de revue réservé au relecteur humain")
