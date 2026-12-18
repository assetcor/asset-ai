"""Messages typés Library. JSON validé par schéma. Aucun chiffre en texte libre."""

from __future__ import annotations

from datetime import date
from typing import FrozenSet

from asset_ia.akb.library.extract import EXTRACTION_METHODS
from asset_ia.akb.library.search import search
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.relations import propose_relation
from asset_ia.akb.library.studies import create_study
from asset_ia.akb.library.surveillance import apply_retraction_alert
from asset_ia.clock import iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message

SEARCH_SENDERS = frozenset({"investigation", "orchestrator", "validation", "response"})
REGISTER_SENDERS = frozenset({"source_adapter"})
STUDY_SENDERS = frozenset({"investigation"})
RELATION_SENDERS = frozenset({"investigation"})
ALERT_SENDERS = frozenset({"surveillance"})
VALIDATION_SENDERS = frozenset({"validation", "orchestrator", "response", "investigation"})
CITATION_CONTROLS = frozenset({"CK-LB-09", "CK-LB-10"})


def dispatch(library: ResearchLibrary, message: dict) -> dict:
    kind = message["message_type"]
    sender = message["sender"]
    payload = message["payload"]
    if kind == "library.search.request":
        _require_sender(sender, SEARCH_SENDERS)
        validate("library_search_request.v1.json", payload)
        result = search(library, payload["query"])
        if payload.get("request_id"):
            result["request_id"] = payload["request_id"]
        validate("library_search_result.v1.json", result)
        return _reply(library, message, "library.search.result", result)
    if kind == "library.document.register":
        _require_sender(sender, REGISTER_SENDERS)
        validate("library_document_register.v1.json", payload)
        return _reply(library, message, "library.validation.result", _register(library, sender, payload))
    if kind == "library.study.register":
        _require_sender(sender, STUDY_SENDERS)
        validate("library_study_register.v1.json", payload)
        stored = create_study(library, actor=sender, **payload)
        result = {
            "accepted": True,
            "controls": ["CK-LB-11"],
            "object_id": stored["study_id"],
        }
        validate("library_validation_result.v1.json", result)
        return _reply(library, message, "library.validation.result", result)
    if kind == "library.relation.propose":
        _require_sender(sender, RELATION_SENDERS)
        validate("library_relation_propose.v1.json", payload)
        stored = propose_relation(library, actor=sender, **payload)
        result = {
            "accepted": True,
            "controls": ["CK-LB-12"],
            "object_id": stored["relation_id"],
        }
        validate("library_validation_result.v1.json", result)
        return _reply(library, message, "library.validation.result", result)
    if kind == "library.retraction.alert":
        _require_sender(sender, ALERT_SENDERS)
        validate("library_retraction_alert.v1.json", payload)
        stored = apply_retraction_alert(library, actor=sender, **payload)
        result = {
            "accepted": True,
            "controls": ["LB-05"],
            "object_id": stored["document_id"],
        }
        validate("library_validation_result.v1.json", result)
        return _reply(library, message, "library.validation.result", result)
    if kind == "library.validation.request":
        _require_sender(sender, VALIDATION_SENDERS)
        validate("library_validation_request.v1.json", payload)
        return _reply(
            library,
            message,
            "library.validation.result",
            _check_citation(library, payload),
        )
    raise AssetError(PRECONDITION_FAILED, f"message Library non aiguillé : {kind}")


def _register(library: ResearchLibrary, sender: str, payload: dict) -> dict:
    method = payload["extraction_method"]
    if method not in EXTRACTION_METHODS:
        raise AssetError(INPUT_INVALID, "CK-LB-05 : méthode d'extraction inconnue")
    if method in {"ocr", "texte_natif"}:
        raise AssetError(INPUT_INVALID, "enregistrement JSON : api_metadata ou manuel seulement")
    stored = library.create_document(
        actor=sender,
        source_id=payload["source_id"],
        title=payload["title"],
        language=payload["language"],
        published_on=date.fromisoformat(payload["published_on"]),
        version_published_on=date.fromisoformat(payload["version_published_on"]),
        license_class=payload["license_class"],
        doc_type=payload["doc_type"],
        authors=payload.get("authors"),
        organization=payload.get("organization"),
        abstract=payload.get("abstract"),
        external_ids=payload.get("external_ids"),
        access_conditions=payload.get("access_conditions"),
        peer_reviewed=payload.get("peer_reviewed"),
        version_label=payload.get("version_label") or "v1",
    )
    version = library.versions[stored["current_version_id"]]
    version["extraction_method"] = method
    result = {
        "accepted": True,
        "controls": ["CK-LB-01"],
        "object_id": stored["document_id"],
    }
    validate("library_validation_result.v1.json", result)
    return result


def _check_citation(library: ResearchLibrary, payload: dict) -> dict:
    controls = payload["controls"]
    if set(controls) - CITATION_CONTROLS:
        raise AssetError(INPUT_INVALID, "contrôle Library inconnu de cette étape")
    citation = payload["citation"]
    try:
        passage = library.resolve_citation(citation["passage_id"], citation["quote"])
    except AssetError as error:
        result = {
            "accepted": False,
            "controls": list(controls),
            "passage_id": citation["passage_id"],
            "error": error.to_object(),
        }
        validate("library_validation_result.v1.json", result)
        return result
    result = {
        "accepted": True,
        "controls": list(controls),
        "passage_id": passage["passage_id"],
    }
    validate("library_validation_result.v1.json", result)
    return result


def _require_sender(sender: str, allowed: FrozenSet[str]) -> None:
    if sender not in allowed:
        raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")


def _reply(library: ResearchLibrary, message: dict, message_type: str, payload: dict) -> dict:
    now = library.governance.clock.now()
    return build_message(
        message_type=message_type,
        message_id=new_object_id("msg-", now=now),
        task_id=message["task_id"],
        sent_at=iso_utc(now),
        sender="library",
        payload=payload,
    )
