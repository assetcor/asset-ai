"""Relations proposées et divergences. Un agent propose ; un humain valide."""

from __future__ import annotations

from typing import List

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.values import reject_floats

RELATION_TYPES = frozenset(
    {
        "uses",
        "cites",
        "confirms",
        "partially_confirms",
        "contradicts",
        "not_comparable",
        "replicates",
        "fails_to_replicate",
        "updates",
        "supersedes",
        "derived_from",
    }
)
DIVERGENCE_RELATIONS = frozenset({"contradicts", "fails_to_replicate", "not_comparable"})
DIVERGENCE_STATUSES = frozenset({"ouverte", "expliquee", "non_resolue"})
DIVERGENCE_TRANSITIONS = {
    "ouverte": frozenset({"expliquee", "non_resolue"}),
    "expliquee": frozenset(),
    "non_resolue": frozenset(),
}
CAUSE_KEYS = ("periode", "donnees", "definitions", "methode", "population")


def propose_relation(library: ResearchLibrary, *, actor: str, **fields) -> dict:
    if actor != "investigation":
        raise AssetError(PRECONDITION_FAILED, "seule l'investigation propose une relation")
    from_id = fields.get("from_id")
    to_id = fields.get("to_id")
    relation = fields.get("relation")
    note = fields.get("note")
    if not from_id or not to_id or from_id == to_id:
        raise AssetError(INPUT_INVALID, "from_id et to_id distincts obligatoires")
    if relation not in RELATION_TYPES:
        raise AssetError(INPUT_INVALID, "type de relation inconnu")
    if not isinstance(note, str) or not note.strip():
        raise AssetError(INPUT_INVALID, "justification obligatoire")
    _known(library, from_id)
    _known(library, to_id)
    passages = _passages(library, fields.get("passages"))
    reject_floats(fields, "relation")
    library._relation_seq += 1
    relation_id = f"rel-{library._relation_seq:04d}"
    record = {
        "relation_id": relation_id,
        "from_id": from_id,
        "to_id": to_id,
        "relation": relation,
        "note": note,
        "passages": passages,
        "created_by": actor,
        "human_validated": False,
        "divergence_id": None,
        "created_at": iso_utc(library.governance.clock.now()),
    }
    if relation in DIVERGENCE_RELATIONS:
        divergence = _open_divergence(
            library,
            actor=actor,
            from_id=from_id,
            to_id=to_id,
            question=fields.get("question"),
            causes=fields.get("causes"),
            note=note,
        )
        record["divergence_id"] = divergence["divergence_id"]
    library.relations[relation_id] = record
    library.governance.journal.append(
        actor=actor,
        action="library.relation.propose",
        details={"relation_id": relation_id, "relation": relation, "to_id": to_id},
    )
    return dict(record)


def validate_relation(library: ResearchLibrary, relation_id: str, *, actor: str) -> dict:
    if relation_id not in library.relations:
        raise AssetError(INPUT_INVALID, "relation inconnue")
    if actor != "validation":
        raise AssetError(PRECONDITION_FAILED, "CK-LB-12 : relation non validée tant qu'un humain n'a pas statué")
    record = library.relations[relation_id]
    if record["human_validated"]:
        raise AssetError(PRECONDITION_FAILED, "relation déjà validée")
    record["human_validated"] = True
    library.governance.journal.append(
        actor=actor,
        action="library.relation.validate",
        details={"relation_id": relation_id},
    )
    return dict(record)


def set_divergence_status(
    library: ResearchLibrary,
    divergence_id: str,
    *,
    actor: str,
    status: str,
) -> dict:
    if divergence_id not in library.divergences:
        raise AssetError(INPUT_INVALID, "divergence inconnue")
    if status not in DIVERGENCE_STATUSES:
        raise AssetError(INPUT_INVALID, "statut de divergence inconnu")
    record = library.divergences[divergence_id]
    current = record["status"]
    if status not in DIVERGENCE_TRANSITIONS[current]:
        raise AssetError(PRECONDITION_FAILED, f"transition {current} → {status} refusée")
    if actor != "validation":
        raise AssetError(PRECONDITION_FAILED, "un agent ne clôt pas une divergence")
    record["status"] = status
    record["status_at"] = iso_utc(library.governance.clock.now())
    library.governance.journal.append(
        actor=actor,
        action="library.divergence.status",
        details={"divergence_id": divergence_id, "from": current, "to": status},
    )
    return dict(record)


def display_divergence(library: ResearchLibrary, divergence_id: str) -> dict:
    if divergence_id not in library.divergences:
        raise AssetError(INPUT_INVALID, "divergence inconnue")
    divergence = dict(library.divergences[divergence_id])
    versions: List[dict] = []
    for object_id in divergence["object_ids"]:
        if object_id in library.studies:
            versions.append(dict(library.studies[object_id]))
        elif object_id in library.documents:
            versions.append(dict(library.documents[object_id]))
        else:
            raise AssetError(PRECONDITION_FAILED, "version de divergence introuvable")
    return {"divergence": divergence, "versions": versions}


def _open_divergence(
    library: ResearchLibrary,
    *,
    actor: str,
    from_id: str,
    to_id: str,
    question: object,
    causes: object,
    note: str,
) -> dict:
    if not isinstance(question, str) or not question.strip():
        raise AssetError(INPUT_INVALID, "question de divergence obligatoire")
    if not isinstance(causes, dict):
        raise AssetError(INPUT_INVALID, "causes de divergence obligatoires")
    missing = [key for key in CAUSE_KEYS if key not in causes]
    if missing:
        raise AssetError(INPUT_INVALID, f"cause de divergence manquante : {missing[0]}")
    if any(key not in CAUSE_KEYS for key in causes):
        raise AssetError(INPUT_INVALID, "cause de divergence inconnue")
    reject_floats(causes, "causes")
    if not any(isinstance(causes[key], str) and causes[key].strip() for key in CAUSE_KEYS):
        raise AssetError(INPUT_INVALID, "au moins une cause de divergence renseignée")
    library._divergence_seq += 1
    divergence_id = f"div-{library._divergence_seq:04d}"
    now = iso_utc(library.governance.clock.now())
    record = {
        "divergence_id": divergence_id,
        "question": question,
        "document_ids": _document_ids(library, from_id) + [
            item for item in _document_ids(library, to_id) if item not in _document_ids(library, from_id)
        ],
        "object_ids": [from_id, to_id],
        "causes": {key: causes[key] for key in CAUSE_KEYS},
        "status": "ouverte",
        "status_at": now,
        "note": note,
        "created_by": actor,
        "created_at": now,
    }
    library.divergences[divergence_id] = record
    return dict(record)


def _passages(library: ResearchLibrary, values: object) -> list:
    if not isinstance(values, list) or not values:
        raise AssetError(INPUT_INVALID, "passages à l'appui obligatoires")
    stored = []
    for item in values:
        if not isinstance(item, dict) or "passage_id" not in item or "quote" not in item:
            raise AssetError(INPUT_INVALID, "passage d'appui sans identifiant")
        library.resolve_citation(item["passage_id"], item["quote"])
        stored.append({"passage_id": item["passage_id"], "quote": item["quote"]})
    return stored


def _known(library: ResearchLibrary, object_id: str) -> None:
    if object_id in library.studies or object_id in library.documents:
        return
    raise AssetError(PRECONDITION_FAILED, "objet de relation inconnu")


def _document_ids(library: ResearchLibrary, object_id: str) -> List[str]:
    if object_id in library.studies:
        found: List[str] = []
        for item in library.studies[object_id]["sources_used"]:
            document_id = item["document_id"]
            if document_id not in found:
                found.append(document_id)
        return found
    return [object_id]
