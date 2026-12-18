"""Contrôles automatiques. Ne remplace pas la revue humaine. Aucun fournisseur externe."""

from __future__ import annotations

from typing import Optional

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.ids import require_id
from asset_ia.validation.catalog import GATES, require_controls


def run_check(
    *,
    envelope: Optional[dict] = None,
    item_id: Optional[str] = None,
    citation: Optional[dict] = None,
    reviewer: Optional[str] = None,
    knowledge: Optional[CoreKnowledge] = None,
    library: Optional[ResearchLibrary] = None,
    controls: Optional[list] = None,
) -> dict:
    selected = require_controls(controls)
    kinds = [item for item in (envelope, item_id, citation) if item is not None]
    if reviewer is not None:
        kinds.append(reviewer)
    if not kinds:
        raise AssetError(INPUT_INVALID, "objet de contrôle obligatoire")
    if envelope is not None and (item_id is not None or citation is not None):
        raise AssetError(INPUT_INVALID, "un seul objet par contrôle")
    if item_id is not None and citation is not None:
        raise AssetError(INPUT_INVALID, "un seul objet par contrôle")
    if envelope is not None:
        _expect(selected, GATES["envelope"])
        return _check_envelope(envelope)
    if citation is not None:
        _expect(selected, GATES["citation"])
        return _check_citation(citation, library)
    if reviewer is not None:
        _expect(selected, GATES["review_independence"])
        return _check_independence(item_id, reviewer, knowledge)
    _expect(selected, GATES["knowledge_item"])
    return _check_item(item_id, knowledge)


def _expect(selected: tuple, gate: tuple) -> None:
    if selected and any(item not in gate for item in selected):
        raise AssetError(INPUT_INVALID, "contrôle hors porte demandée")


def _check_envelope(envelope: dict) -> dict:
    try:
        validate("result_envelope.v1.json", envelope)
        ref = envelope.get("knowledge_ref")
        if ref is not None:
            require_id(ref["key"], "ck.")
    except AssetError as error:
        return {
            "accepted": False,
            "controls": list(GATES["envelope"]),
            "error": error.to_object(),
        }
    return {"accepted": True, "controls": list(GATES["envelope"])}


def _check_item(item_id: Optional[str], knowledge: Optional[CoreKnowledge]) -> dict:
    if knowledge is None:
        raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
    try:
        require_id(item_id, "ck.")
        item = knowledge.items.get(item_id)
        if item is None:
            raise AssetError(INPUT_INVALID, "fiche inconnue")
        version_id = item["current_version_id"]
        links = [row for row in knowledge.evidence.values() if row["version_id"] == version_id]
        if not links:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : aucun lien de preuve résolu")
    except AssetError as error:
        return {
            "accepted": False,
            "controls": list(GATES["knowledge_item"]),
            "error": error.to_object(),
        }
    return {"accepted": True, "controls": list(GATES["knowledge_item"]), "object_id": item_id}


def _check_citation(citation: dict, library: Optional[ResearchLibrary]) -> dict:
    if library is None:
        raise AssetError(PRECONDITION_FAILED, "library non attachée")
    if not isinstance(citation, dict) or "passage_id" not in citation or "quote" not in citation:
        raise AssetError(INPUT_INVALID, "citation : passage_id et quote obligatoires")
    controls = list(GATES["citation"])
    try:
        passage = library.resolve_citation(citation["passage_id"], citation["quote"])
    except AssetError as error:
        return {
            "accepted": False,
            "controls": controls,
            "passage_id": citation["passage_id"],
            "error": error.to_object(),
        }
    return {"accepted": True, "controls": controls, "passage_id": passage["passage_id"]}


def _check_independence(
    item_id: Optional[str],
    reviewer: str,
    knowledge: Optional[CoreKnowledge],
) -> dict:
    if knowledge is None:
        raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
    try:
        require_id(item_id, "ck.")
        item = knowledge.items.get(item_id)
        if item is None:
            raise AssetError(INPUT_INVALID, "fiche inconnue")
        proposer = item.get("proposer") or knowledge.versions[item["current_version_id"]]["created_by"]
        if reviewer == proposer:
            raise AssetError(
                PRECONDITION_FAILED,
                "T-GV-16 / KC-10 : le proposant ne valide pas",
            )
        if reviewer != "validation":
            raise AssetError(PRECONDITION_FAILED, "KC-10 : seul le relecteur humain statue")
    except AssetError as error:
        return {
            "accepted": False,
            "controls": list(GATES["review_independence"]),
            "object_id": item_id,
            "error": error.to_object(),
        }
    return {
        "accepted": True,
        "controls": list(GATES["review_independence"]),
        "object_id": item_id,
    }
