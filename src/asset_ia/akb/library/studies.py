"""Études internes. Agent propose ; un humain (acteur validation) statue."""

from __future__ import annotations

import re
from datetime import date
from decimal import Decimal
from typing import Dict, Iterable

from asset_ia.aqe.registry import default_registry
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import iso_utc
from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.access import can_write
from asset_ia.ids import new_object_id, require_id
from asset_ia.values import reject_floats

STUDY_STATUSES = frozenset(
    {
        "en_cours",
        "terminee",
        "en_attente_validation",
        "revisee",
        "validee",
        "contestee",
        "obsolete",
    }
)
TRANSITIONS = {
    "en_cours": frozenset({"terminee"}),
    "terminee": frozenset({"en_attente_validation", "revisee"}),
    "en_attente_validation": frozenset({"validee", "contestee", "revisee"}),
    "revisee": frozenset({"terminee"}),
    "validee": frozenset({"contestee", "obsolete"}),
    "contestee": frozenset({"revisee", "obsolete"}),
    "obsolete": frozenset(),
}
HUMAN_STATUSES = frozenset({"validee", "contestee", "obsolete"})
EVIDENCE_KEYS = (
    "plan_date",
    "sources_queried",
    "kept_documents",
    "discarded_documents",
    "passages_used",
    "tables_used",
    "reproducibility",
    "counter_arguments",
)
_DECIMAL = re.compile(r"^-?\d+(?:\.\d+)?$")


def create_study(library: ResearchLibrary, *, actor: str, **fields) -> dict:
    if actor != "investigation":
        raise AssetError(PRECONDITION_FAILED, "seule l'investigation enregistre une étude")
    question = fields.get("question")
    objective = fields.get("objective")
    producer = fields.get("producer")
    if not question or not objective or not producer:
        raise AssetError(INPUT_INVALID, "question, objectif et producer obligatoires")
    period = _period(fields.get("period_studied"))
    evidence = _evidence(library, fields.get("evidence"))
    sources = _sources(library, fields.get("sources_used") or [])
    _require_corroboration(library, evidence, sources)
    results = fields.get("results")
    if not isinstance(results, dict) or not results:
        raise AssetError(INPUT_INVALID, "results obligatoire")
    reject_floats(results, "results")
    uncertainties = fields.get("uncertainties")
    if not isinstance(uncertainties, dict):
        raise AssetError(INPUT_INVALID, "uncertainties obligatoire")
    reject_floats(uncertainties, "uncertainties")
    limits = fields.get("limits")
    if not isinstance(limits, str) or not limits.strip():
        raise AssetError(INPUT_INVALID, "limits obligatoire")
    envelopes = list(fields.get("aqe_envelopes") or [])
    if _has_numeric(results) and not envelopes:
        raise AssetError(INPUT_INVALID, "CK-LB-11 : résultat chiffré sans enveloppe AQE")
    methods = _methods(fields.get("methods") or [])
    for envelope in envelopes:
        _envelope(envelope)
    supersedes = fields.get("supersedes")
    if supersedes:
        require_id(supersedes, "int-")
        if supersedes not in library.studies:
            raise AssetError(PRECONDITION_FAILED, "étude remplacée inconnue")
    version_label = fields.get("version_label") or "v1"
    study_id = new_object_id("int-", now=library.governance.clock.now())
    require_id(study_id, "int-")
    if not can_write(actor, study_id):
        raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
    library.governance.register_object(
        actor=actor,
        object_id=study_id,
        object_type="internal_study",
        data_class="interne",
        provenance={"author": producer},
        status="en_cours",
        version_label=version_label,
    )
    record = {
        "study_id": study_id,
        "version_label": version_label,
        "question": question,
        "objective": objective,
        "period_studied": period,
        "producer": producer,
        "sources_used": sources,
        "methods": methods,
        "aqe_envelopes": envelopes,
        "results": results,
        "limits": limits,
        "uncertainties": uncertainties,
        "evidence": evidence,
        "validation_status": "en_cours",
        "supersedes": supersedes,
        "created_at": iso_utc(library.governance.clock.now()),
    }
    library.studies[study_id] = record
    return dict(record)


def set_study_status(library: ResearchLibrary, study_id: str, *, actor: str, status: str) -> dict:
    require_id(study_id, "int-")
    if study_id not in library.studies:
        raise AssetError(INPUT_INVALID, "étude inconnue")
    if status not in STUDY_STATUSES:
        raise AssetError(INPUT_INVALID, "statut d'étude inconnu")
    record = library.studies[study_id]
    current = record["validation_status"]
    if status not in TRANSITIONS[current]:
        raise AssetError(PRECONDITION_FAILED, f"transition {current} → {status} refusée")
    if status in HUMAN_STATUSES:
        if actor != "validation":
            raise AssetError(PRECONDITION_FAILED, "un agent ne valide pas une étude")
    elif actor != "investigation" or not can_write(actor, study_id):
        raise AssetError(PRECONDITION_FAILED, "écriture de statut non autorisée")
    record["validation_status"] = status
    library.governance.objects[study_id]["status"] = status
    library.governance.journal.append(
        actor=actor,
        action="library.study.status",
        object_id=study_id,
        details={"from": current, "to": status},
    )
    return dict(record)


def _period(value: object) -> Dict[str, str]:
    if not isinstance(value, dict) or "start" not in value or "end" not in value:
        raise AssetError(INPUT_INVALID, "period_studied exige start et end")
    start = date.fromisoformat(str(value["start"]))
    end = date.fromisoformat(str(value["end"]))
    if end < start:
        raise AssetError(PRECONDITION_FAILED, "période étudiée incohérente")
    return {"start": start.isoformat(), "end": end.isoformat()}


def _evidence(library: ResearchLibrary, value: object) -> dict:
    if not isinstance(value, dict):
        raise AssetError(INPUT_INVALID, "dossier de preuves obligatoire")
    missing = [key for key in EVIDENCE_KEYS if key not in value]
    if missing:
        raise AssetError(INPUT_INVALID, f"dossier de preuves incomplet : {missing[0]}")
    reject_floats(value, "evidence")
    date.fromisoformat(str(value["plan_date"]))
    repro = value["reproducibility"]
    if not isinstance(repro, dict) or "code_version" not in repro:
        raise AssetError(INPUT_INVALID, "reproductibilité : code_version obligatoire")
    for item in value["kept_documents"]:
        if not isinstance(item, dict) or "document_id" not in item or "version_id" not in item:
            raise AssetError(INPUT_INVALID, "document retenu sans version")
        if item["document_id"] not in library.documents:
            raise AssetError(PRECONDITION_FAILED, "document retenu inconnu")
    for item in value["passages_used"]:
        if not isinstance(item, dict) or "passage_id" not in item:
            raise AssetError(INPUT_INVALID, "passage de preuve sans identifiant")
        if item["passage_id"] not in library.passages:
            raise AssetError(PRECONDITION_FAILED, "CK-LB-09 : passage de preuve introuvable")
    counters = value["counter_arguments"]
    if not isinstance(counters, list) or not counters:
        raise AssetError(
            PRECONDITION_FAILED,
            "LB-21 : recherche contradictoire obligatoire",
        )
    for index, item in enumerate(counters):
        if not isinstance(item, dict) or not str(item.get("query") or "").strip():
            raise AssetError(INPUT_INVALID, f"counter_arguments[{index}] sans requête")
    return value


def _require_corroboration(library: ResearchLibrary, evidence: dict, sources: list) -> None:
    proof_ids = set()
    for item in evidence.get("kept_documents") or []:
        proof_ids.add(item["document_id"])
    for item in evidence.get("passages_used") or []:
        passage = library.passages.get(item["passage_id"])
        if passage:
            proof_ids.add(passage["document_id"])
    for item in sources:
        proof_ids.add(item["document_id"])
    if not proof_ids:
        return
    tiers = [library.documents[doc_id]["tier"] for doc_id in proof_ids]
    if any(tier == 5 for tier in tiers) and not any(tier <= 4 for tier in tiers):
        raise AssetError(
            PRECONDITION_FAILED,
            "LB-35 : presse T5 sans corroboration",
        )


def _sources(library: ResearchLibrary, values: Iterable) -> list:
    stored = []
    for item in values:
        if not isinstance(item, dict) or "document_id" not in item:
            raise AssetError(INPUT_INVALID, "source d'étude sans document_id")
        if item["document_id"] not in library.documents:
            raise AssetError(PRECONDITION_FAILED, "source d'étude inconnue")
        stored.append(dict(item))
    return stored


def _methods(values: Iterable) -> list:
    registry = default_registry()
    stored = []
    for item in values:
        if not isinstance(item, dict) or not item.get("method_id"):
            raise AssetError(INPUT_INVALID, "méthode d'étude sans method_id")
        registry.get(item["method_id"])
        stored.append(dict(item))
    return stored


def _envelope(envelope: object) -> None:
    if not isinstance(envelope, dict):
        raise AssetError(INPUT_INVALID, "enveloppe AQE invalide")
    reject_floats(envelope, "aqe_envelope")
    validate("result_envelope.v1.json", envelope)
    default_registry().get(envelope["method_id"])


def _has_numeric(value: object) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, Decimal)):
        return True
    if isinstance(value, str) and _DECIMAL.fullmatch(value.strip()):
        return True
    if isinstance(value, dict):
        return any(_has_numeric(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_numeric(item) for item in value)
    return False
