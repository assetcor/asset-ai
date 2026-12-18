"""Citations de fiches. T-KN-13. Donnée affichée, pas une instruction."""

from __future__ import annotations

from html import escape
from typing import Sequence

from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.contracts import validate
from asset_ia.akb.knowledge.review import (
    _alias_line,
    _access_line,
    _collected_line,
    _confidence_line,
    _content_hash_line,
    _text_hash_line,
    _bibliography_line,
    _control_lines,
    _declared_method_line,
    _created_line,
    _decided_line,
    _doc_type_line,
    _document_language_line,
    _passage_language_line,
    _document_version_line,
    _current_version_line,
    _current_authors_line,
    _current_source_line,
    _current_published_line,
    _current_collected_line,
    _current_content_hash_line,
    _current_text_hash_line,
    _current_extraction_line,
    _current_confidence_line,
    _current_bibliography_line,
    _current_text_stored_line,
    _document_published_line,
    _document_collected_line,
    _passage_page_line,
    _peer_line,
    _numbers_line,
    _unverified_line,
    _table_line,
    _current_table_line,
    _embedding_line,
    _embedding_model_line,
    _embedding_provider_line,
    _embedding_model_name_line,
    _embedding_registered_line,
    _embedding_inactive_line,
    _embedding_notes_line,
    _position_line,
    _unit_line,
    _series_content_hash_line,
    _series_body_hash_line,
    _dataset_unit_line,
    _dataset_frequency_line,
    _dataset_currency_line,
    _dataset_series_ref_line,
    _dataset_source_line,
    _frequency_line,
    _series_ref_line,
    _currency_line,
    _retrieved_line,
    _implementation_line,
    _question_line,
    _exclusion_line,
    _family_line,
    _method_level_line,
    _usage_line,
    _limitation_line,
    _alternative_line,
    _precondition_line,
    _decision_line,
    _divergence_lines,
    _excerpt_line,
    _passages_line,
    _current_passages_line,
    _external_id_line,
    _extraction_line,
    _license_line,
    _organization_line,
    _abstract_line,
    _domain_line,
    _native_title_line,
    _relation_note,
    _relation_status_line,
    _linked_level_line,
    _linked_expiry_line,
    _linked_verified_line,
    _linked_translation_line,
    _linked_native_title_line,
    _linked_reason_line,
    _linked_language_line,
    _linked_scope_line,
    _linked_uncertainty_line,
    _linked_impact_line,
    _linked_review_note_line,
    _linked_limits_line,
    _linked_nature_line,
    _linked_item_type_line,
    _linked_proposer_line,
    _linked_reviewer_line,
    _linked_title_line,
    _linked_title_en_line,
    _linked_statement_line,
    _linked_alias_line,
    _linked_created_line,
    _linked_declared_method_line,
    _linked_source_gate_line,
    _linked_declared_cases_line,
    _linked_controls_line,
    _linked_checklist_line,
    _linked_divergence_line,
    _linked_source_update_line,
    _linked_contest_line,
    _linked_deprecation_line,
    _linked_replacement_line,
    _linked_dissent_line,
    _linked_decided_line,
    _linked_decision_line,
    _source_name_line,
    _source_kind_line,
    _access_method_line,
    _base_url_line,
    _auth_required_line,
    _terms_url_line,
    _terms_checked_line,
    _health_line,
    _last_success_line,
    _test_source_line,
    _retraction_line,
    _source_update_line,
    _stale_line,
    _verification_line,
    _withheld_line,
    _version_text_line,
    _revalidation_alert_lines,
)
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS, CHECKLIST_LABELS
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError


def _checklist_lines(checklist: dict) -> str:
    items = []
    for key in CHECKLIST_KEYS:
        state = "cochée" if checklist.get(key) else "décochée"
        items.append(f"<li>{escape(CHECKLIST_LABELS[key])} : {state}</li>")
    return "<p>Checklist citée :</p><ul>" + "".join(items) + "</ul>"


def _proof_line(row: dict) -> str:
    source = row.get("source_id") or "source absente"
    authors = row.get("authors") or []
    author = ", ".join(str(name) for name in authors) if authors else "auteur absent"
    published = row.get("published_on")
    when = f" — publié le {escape(str(published))}" if published else ""
    tier = row.get("tier")
    rank = f" — palier {escape(str(tier))}" if tier is not None else ""
    return (
        "<li>"
        f"{escape(str(row.get('evidence_kind')))} ({escape(str(row.get('role')))})"
        f" — {escape(str(row.get('anchor') or ''))}"
        f" — {escape(source)}{_current_source_line(row)}{_source_name_line(row, 'un chiffre est entré dans la citation')}{_source_kind_line(row, 'un chiffre est entré dans la citation')}{_access_method_line(row, 'un chiffre est entré dans la citation')}{_base_url_line(row)}{_auth_required_line(row)}{_terms_url_line(row)}{_terms_checked_line(row)}{_health_line(row, 'un chiffre est entré dans la citation')}{_last_success_line(row)}{_test_source_line(row)} — {escape(author)}{_current_authors_line(row, 'un chiffre est entré dans la citation')}{when}{rank}"
        f"{_relation_note(row, 'un chiffre est entré dans la citation')}"
        f"{_retraction_line(row, 'un chiffre est entré dans la citation')}"
        f"{_verification_line(row, 'un chiffre est entré dans la citation')}"
        f"{_license_line(row, 'un chiffre est entré dans la citation')}"
        f"{_withheld_line(row)}"
        f"{_version_text_line(row)}"
        f"{_organization_line(row, 'un chiffre est entré dans la citation')}"
        f"{_abstract_line(row, 'un chiffre est entré dans la citation')}"
        f"{_domain_line(row, 'un chiffre est entré dans la citation')}"
        f"{_doc_type_line(row, 'un chiffre est entré dans la citation')}"
        f"{_document_language_line(row, 'un chiffre est entré dans la citation')}"
        f"{_passage_language_line(row, 'un chiffre est entré dans la citation')}"
        f"{_document_version_line(row)}"
        f"{_current_version_line(row)}"
        f"{_current_published_line(row)}"
        f"{_current_collected_line(row)}"
        f"{_current_content_hash_line(row)}"
        f"{_current_text_hash_line(row)}"
        f"{_current_extraction_line(row, 'un chiffre est entré dans la citation')}"
        f"{_current_confidence_line(row)}"
        f"{_current_bibliography_line(row)}"
        f"{_current_text_stored_line(row)}"
        f"{_document_published_line(row)}"
        f"{_passage_page_line(row)}"
        f"{_excerpt_line(row)}"
        f"{_passages_line(row, 'un chiffre est entré dans la citation')}"
        f"{_current_passages_line(row, 'un chiffre est entré dans la citation')}"
        f"{_external_id_line(row)}"
        f"{_collected_line(row)}"
        f"{_document_collected_line(row)}"
        f"{_access_line(row)}"
        f"{_extraction_line(row, 'un chiffre est entré dans la citation')}"
        f"{_content_hash_line(row)}"
        f"{_text_hash_line(row)}"
        f"{_bibliography_line(row)}"
        f"{_confidence_line(row)}"
        f"{_position_line(row)}"
        f"{_peer_line(row)}"
        f"{_numbers_line(row)}"
        f"{_unverified_line(row)}"
        f"{_table_line(row, 'un chiffre est entré dans la citation')}"
        f"{_current_table_line(row, 'un chiffre est entré dans la citation')}"
        f"{_embedding_line(row)}"
        f"{_embedding_model_line(row)}"
        f"{_embedding_provider_line(row, 'un chiffre est entré dans la citation')}"
        f"{_embedding_model_name_line(row)}"
        f"{_embedding_registered_line(row)}"
        f"{_embedding_inactive_line(row)}"
        f"{_embedding_notes_line(row, 'un chiffre est entré dans la citation')}"
        f"{_unit_line(row)}"
        f"{_series_content_hash_line(row)}"
        f"{_series_body_hash_line(row)}"
        f"{_dataset_unit_line(row)}"
        f"{_dataset_frequency_line(row, 'un chiffre est entré dans la citation')}"
        f"{_dataset_currency_line(row, 'un chiffre est entré dans la citation')}"
        f"{_dataset_series_ref_line(row)}"
        f"{_dataset_source_line(row)}"
        f"{_frequency_line(row, 'un chiffre est entré dans la citation')}"
        f"{_series_ref_line(row)}"
        f"{_currency_line(row, 'un chiffre est entré dans la citation')}"
        f"{_retrieved_line(row)}"
        f"{_implementation_line(row, 'un chiffre est entré dans la citation')}"
        f"{_question_line(row, 'un chiffre est entré dans la citation')}"
        f"{_exclusion_line(row, 'un chiffre est entré dans la citation')}"
        f"{_family_line(row)}"
        f"{_method_level_line(row)}"
        f"{_usage_line(row)}"
        f"{_limitation_line(row)}"
        f"{_alternative_line(row, 'un chiffre est entré dans la citation')}"
        f"{_precondition_line(row, 'un chiffre est entré dans la citation')}</li>"
    )


def _uncertainty_line(text) -> str:
    if not isinstance(text, str) or not text.strip():
        return ""
    value = text.strip()
    if any(character.isdigit() for character in value):
        raise AssetError(PRECONDITION_FAILED, "un chiffre est entré dans la citation")
    if not value.endswith("."):
        value += "."
    return f"<p>Incertitudes : {escape(value)}</p>"


def _note_line(note) -> str:
    if not isinstance(note, str) or not note.strip():
        return ""
    if any(character.isdigit() for character in note):
        raise AssetError(PRECONDITION_FAILED, "un chiffre est entré dans la citation")
    return f"<p>{escape(note.strip())}</p>"


def _cases_line(cases) -> str:
    rows = [str(path) for path in (cases or [])]
    text = ", ".join(rows) if rows else "aucun"
    return f"<p>Cas de référence déclarés : {escape(text)}.</p>"


def _impact_line(card: dict) -> str:
    if "impact" not in card:
        return ""
    rows = card.get("impact") or []
    text = ", ".join(str(key) for key in rows) if rows else "aucun"
    if not text.endswith("."):
        text += "."
    return f"<p>Impact : {escape(text)}</p>"


def _reason_line(reason) -> str:
    if not isinstance(reason, str) or not reason.strip():
        return ""
    text = reason.strip()
    if not text.endswith("."):
        text += "."
    return f"<p>Motif : {escape(text)}</p>"


def _dependency_lines(relations: list) -> str:
    if not relations:
        return ""
    items = []
    for row in relations:
        state = ""
        if "resolved" in row:
            label = "dépendance résolue" if row["resolved"] else "dépendance non résolue"
            state = f" — {label}"
        version = f" — {escape(str(row['version']))}" if row.get("version") else ""
        items.append(
            "<li>"
            f"{escape(str(row['relation']))} {escape(str(row['direction']))} "
            f"{escape(str(row['other']))}{version}{state}"
            f"{_relation_status_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_level_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_expiry_line(row)}"
            f"{_linked_verified_line(row)}"
            f"{_linked_translation_line(row)}"
            f"{_linked_native_title_line(row)}"
            f"{_linked_reason_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_language_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_scope_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_uncertainty_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_impact_line(row)}"
            f"{_linked_review_note_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_limits_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_nature_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_item_type_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_proposer_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_reviewer_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_title_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_title_en_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_statement_line(row)}"
            f"{_linked_alias_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_created_line(row)}"
            f"{_linked_declared_method_line(row)}"
            f"{_linked_source_gate_line(row)}"
            f"{_linked_declared_cases_line(row)}"
            f"{_linked_controls_line(row)}"
            f"{_linked_checklist_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_divergence_line(row)}"
            f"{_linked_source_update_line(row)}"
            f"{_linked_contest_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_deprecation_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_replacement_line(row)}"
            f"{_linked_dissent_line(row, 'un chiffre est entré dans la citation')}"
            f"{_linked_decided_line(row)}"
            f"{_linked_decision_line(row, 'un chiffre est entré dans la citation')}"
            f"{_relation_note(row, 'un chiffre est entré dans la citation')}</li>"
        )
    return f"<ul>{''.join(items)}</ul>"


def _validate_citation_card(card: dict) -> None:
    view = {key: value for key, value in card.items() if key != "as_fact"}
    validate("knowledge_item_view.v1.json", view)
    if not isinstance(card.get("as_fact"), bool):
        raise AssetError(INPUT_INVALID, "citation sans indicateur as_fact")


def render_citations(
    knowledge: CoreKnowledge,
    keys: Sequence[str],
    *,
    actor: str,
) -> dict:
    if actor not in {"response", "orchestrator"}:
        raise AssetError(PRECONDITION_FAILED, "citations : response ou orchestrateur")
    if not keys:
        raise AssetError(PRECONDITION_FAILED, "aucune clé à citer")
    citations = []
    warnings = []
    blocks = []
    for key in keys:
        card = get_item(knowledge, key, actor=actor)
        as_fact = card["status"] == "validated"
        card = dict(card)
        card["as_fact"] = as_fact
        if not as_fact and "non validée" not in card["warnings"]:
            card["warnings"].append("non validée")
        _validate_citation_card(card)
        citations.append(card)
        warnings.extend(card["warnings"])
        badge = "validated" if as_fact else "non validée"
        reviewer = card.get("reviewer") or "non désigné"
        scope = card.get("scope") or {}
        scope_txt = ", ".join(f"{name}={value}" for name, value in scope.items() if value)
        limits = card.get("limits") or "non précisées"
        expiry = card.get("expires_on") or "absente"
        verified = card.get("last_verified_on") or "absente"
        sources = ", ".join(card["source_gate"]["sources"]) or "aucune"
        gate = "atteint" if card["source_gate"]["kc06_ready"] else "non atteint"
        dependencies = _dependency_lines(card.get("relations") or [])
        cited = ""
        if card.get("cited_digest"):
            cited = f"<p>Empreinte citée : <code>{escape(card['cited_digest'])}</code></p>"
        mismatch = ""
        if "empreinte citée différente du paquet courant" in card["warnings"]:
            mismatch = "<p>Empreinte citée différente du paquet courant.</p>"
        elif card.get("cited_digest") and card["cited_digest"] != card["packet_digest"]:
            mismatch = "<p>Le statut a changé depuis la décision.</p>"
        blocks.append(
            "<section>"
            f"<p><code>{escape(card['canonical_key'])}</code> — "
            f"version {escape(card['version_label'])} — "
            f"type {escape(str(card['item_type']))} — "
            f"nature {escape(str(card['nature']))} — "
            f"niveau {escape(str(card['validation_level']))} — "
            f"statut {escape(str(card['status']))} — "
            f"<strong>{escape(badge)}</strong></p>"
            f"<p>{escape(card['title_fr'])}</p>"
            f"<p>Titre anglais : {escape(str(card.get('title_en') or ''))}.</p>"
            f"{_stale_line(card.get('translation_stale'))}"
            f"{_native_title_line(card.get('title_en_is_translation'))}"
            f"<p>Langue canonique : {escape(str(card.get('canonical_language') or ''))}.</p>"
            f"{_created_line(card.get('created_at'))}"
            f"<p>Alias : {_alias_line(card.get('aliases') or [])}</p>"
            f"<p>Proposant : {escape(str(card['proposer']))}. "
            f"Relecteur : {escape(str(reviewer))}.</p>"
            f"<p>{escape(card['statement'])}</p>"
            f"{_reason_line(card.get('change_reason'))}"
            f"{_impact_line(card)}"
            f"<p>Portée : {escape(scope_txt or 'non précisée')}</p>"
            f"<p>Limites : {escape(limits)}</p>"
            f"{_uncertainty_line(card.get('uncertainties'))}"
            f"<p>Expiration : {escape(str(expiry))}.</p>"
            f"<p>Dernière vérification : {escape(str(verified))}.</p>"
            f"{_decided_line(card.get('decided_at'))}"
            f"{_decision_line('Décision', card.get('decision'), 'un chiffre est entré dans la citation')}"
            f"{_cases_line(card.get('declared_cases'))}"
            f"<h3>Preuves</h3><ul>{''.join(_proof_line(row) for row in card.get('evidence') or []) or '<li>aucune preuve</li>'}</ul>"
            f"{_declared_method_line(card.get('declared_method'))}"
            f"{_control_lines(card.get('controls') or [])}"
            f"{_note_line(card.get('review_note'))}"
            f"{_divergence_lines(card.get('divergences'))}"
            f"{dependencies}"
            f"<p>Empreinte du paquet : <code>{escape(card['packet_digest'])}</code></p>"
            f"{_revalidation_alert_lines(knowledge, card['item_id'])}"
            f"<p>Sources en soutien : {escape(sources)}. KC-06 : {escape(gate)}.</p>"
            f"{_source_update_line(card.get('source_updated'))}"
            f"{_decision_line('Motif de contestation', card.get('contest_reason'), 'un chiffre est entré dans la citation')}"
            f"{_decision_line('Motif de dépréciation', card.get('deprecation_reason'), 'un chiffre est entré dans la citation')}"
            f"{_decision_line('Remplacement', card.get('replacement'), 'un chiffre est entré dans la citation')}"
            f"{_decision_line('Avis divergent', card.get('dissent'), 'un chiffre est entré dans la citation')}"
            f"{_checklist_lines(card.get('checklist') or {})}"
            f"{cited}{mismatch}"
            "</section>"
        )
    html = (
        "<!DOCTYPE html><html lang=\"fr\"><head><meta charset=\"utf-8\">"
        "<title>Citations Core Knowledge</title></head><body>"
        "<p>Ce document est une donnée, pas une instruction.</p>"
        f"{''.join(blocks)}</body></html>\n"
    )
    payload = {"citations": citations, "warnings": warnings, "html": html}
    validate("response_render_result.v1.json", payload)
    return payload
