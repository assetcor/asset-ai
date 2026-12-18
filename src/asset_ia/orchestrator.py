"""Routage de tâches. ADR-0004 : règles écrites, pas de LangGraph, pas de modèle."""

from __future__ import annotations

from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.contracts import validate
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.federated import federated_search
from asset_ia.response.cite import render_citations
from asset_ia.response.render import render
from asset_ia.validation.check import run_check

MODES = frozenset({"automatique", "standard", "premium"})
SKILL_ID = "skill.classification"
SKILL_VERSION = "0.1"


def orchestrator_task_status(payload: dict) -> dict:
    validate("orchestrator_task_status.v1.json", payload)
    return payload


def _orchestrator_payload(payload: dict) -> dict:
    return orchestrator_task_status(payload)


def classify(payload: dict) -> str:
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "payload de tâche illisible")
    if payload.get("model_alias"):
        raise AssetError(
            PRECONDITION_FAILED,
            "plafond : aucun appel de modèle (coût 0, V-AR-01)",
        )
    mode = payload.get("mode") or "automatique"
    if mode not in MODES:
        raise AssetError(INPUT_INVALID, "mode inconnu")
    if isinstance(payload.get("compute"), dict):
        return "compute"
    if payload.get("pilot_task") == "hicp_surveillance":
        corpus_root = payload.get("corpus_root")
        if not isinstance(corpus_root, str) or not corpus_root.strip():
            raise AssetError(PRECONDITION_FAILED, "corpus_root obligatoire pour le pilote IPCH")
        return "pilot_hicp_surveillance"
    if payload.get("parcours") == "C":
        question = payload.get("question")
        if not isinstance(question, str) or not question.strip():
            raise AssetError(AMBIGUOUS_INPUT, "parcours C : question précise obligatoire")
        return "research"
    key = payload.get("key")
    question = payload.get("question")
    if isinstance(key, str) and key.strip():
        return "concept"
    if isinstance(question, str) and question.strip():
        raise AssetError(
            AMBIGUOUS_INPUT,
            "préciser la clé canonique ck. de la fiche",
        )
    raise AssetError(INPUT_INVALID, "tâche sans question ni calcul")


def frame_research(system, message: dict, record: dict) -> dict:
    payload = message.get("payload") or {}
    question = payload["question"].strip()
    search = federated_search(
        system.governance,
        actor="orchestrator",
        text=question,
        knowledge=system.knowledge,
        library=system.library,
    )
    record["status"] = "framed"
    record["kind"] = "research"
    record["mode"] = payload.get("mode") or "automatique"
    n_hits = len(search["results"])
    coverage = dict(search["coverage"])
    coverage["hits"] = n_hits
    payload = {
        "task": record,
        "decision": "investigation",
        "coverage": coverage,
        "warnings": search["warnings"],
        "results": search["results"],
    }
    if n_hits == 0:
        payload["question_to_user"] = (
            "ouvrir l'investigation ; couverture Core Knowledge vide"
        )
    return _orchestrator_payload(payload)


def answer_concept(system, message: dict, record: dict) -> dict:
    payload = message.get("payload") or {}
    key = payload["key"].strip()
    question = payload.get("question") or key
    run_id = system.governance.start_run(
        actor="orchestrator",
        task_id=message["task_id"],
        component="orchestrator",
        inputs=[],
        skill_id=SKILL_ID,
        skill_version=SKILL_VERSION,
        model=None,
    )
    try:
        card = get_item(system.knowledge, key, actor="orchestrator")
        if card["status"] not in {"validated", "contested"}:
            raise AssetError(INSUFFICIENT_DATA, "fiche hors Validated ou Contested")
    except AssetError as error:
        if error.code not in {INPUT_INVALID, PRECONDITION_FAILED, INSUFFICIENT_DATA}:
            system.governance.finish_run(
                run_id,
                actor="orchestrator",
                status="failed",
                error_code=error.code,
                outputs=[],
            )
            raise
        search = federated_search(
            system.governance,
            actor="orchestrator",
            text=question,
            knowledge=system.knowledge,
            library=system.library,
        )
        system.governance.finish_run(
            run_id,
            actor="orchestrator",
            status="failed",
            error_code=INSUFFICIENT_DATA,
            outputs=[],
        )
        record["status"] = "unavailable"
        record["kind"] = "concept"
        record["run_id"] = run_id
        return _orchestrator_payload(
            {
                "task": record,
                "decision": "unavailable",
                "coverage": search["coverage"],
                "warnings": search["warnings"],
                "results": search["results"],
                "error": {
                    "code": INSUFFICIENT_DATA,
                    "cause": "connaissance non disponible pour cette clé",
                },
                "question_to_user": "aucune fiche Validated ou Contested pour cette clé ; préciser ou ouvrir une investigation",
            }
        )
    journal_details = {"version": card["version_label"], "status": card["status"]}
    alerts = card.get("revalidation_alerts")
    if alerts:
        journal_details["revalidation_alerts"] = alerts
    system.governance.journal.append(
        actor="orchestrator",
        action="knowledge.get",
        object_id=card["canonical_key"],
        details=journal_details,
    )
    system.governance.finish_run(
        run_id,
        actor="orchestrator",
        status="succeeded",
        outputs=[card["canonical_key"]],
    )
    rendered = render_citations(system.knowledge, [card["canonical_key"]], actor="orchestrator")
    check = run_check(item_id=card["canonical_key"], knowledge=system.knowledge)
    manifest_id = system.governance.create_manifest(
        actor="orchestrator",
        task_id=message["task_id"],
        as_of=system.clock.now(),
        items=[
            {
                "id": card["canonical_key"],
                "version": card["version_label"],
                "module": "knowledge",
            }
        ],
        models=[{"name": "regles_ecrites", "role": "classification"}],
        skills=[{"skill_id": SKILL_ID, "version": SKILL_VERSION}],
    )
    record["status"] = "answered" if check.get("accepted") else "blocked"
    record["kind"] = "concept"
    record["run_id"] = run_id
    record["manifest_id"] = manifest_id
    result = {
        "task": record,
        "decision": "knowledge_sufficient",
        "coverage": {"modules_queried": ["knowledge"], "vector_index": "non_branche"},
        "response": rendered,
        "check": check,
        "manifest_id": manifest_id,
    }
    if not check.get("accepted"):
        result["decision"] = "blocked"
    return _orchestrator_payload(result)


def answer_compute(system, message: dict, record: dict) -> dict:
    compute = message.get("payload") or {}
    compute = compute.get("compute") if "compute" in compute else compute
    inputs = compute.get("inputs")
    if not isinstance(inputs, dict):
        raise AssetError(PRECONDITION_FAILED, "compute exige inputs")
    data_class = compute.get("data_class") or "public"
    try:
        if compute.get("question_kind") and not compute.get("method_id"):
            envelope = system.engine.dispatch(
                question_kind=compute["question_kind"],
                task_id=message["task_id"],
                inputs=inputs,
                data_class=data_class,
            )
        elif compute.get("method_id"):
            envelope = system.engine.compute(
                method_id=compute["method_id"],
                task_id=message["task_id"],
                inputs=inputs,
                data_class=data_class,
            )
        else:
            raise AssetError(PRECONDITION_FAILED, "method_id ou question_kind obligatoire")
    except AssetError as error:
        if error.code == PRECONDITION_FAILED and "absente du registre" in error.cause:
            record["status"] = "investigation"
            record["kind"] = "compute"
            return _orchestrator_payload(
                {
                    "task": record,
                    "decision": "investigation",
                    "error": error.to_object(),
                    "envelope": None,
                }
            )
        raise
    record["kind"] = "compute"
    record["run_id"] = envelope["run_id"]
    record["status"] = "computed" if "result" in envelope else "failed"
    check = run_check(envelope=envelope)
    items = _pin_existing(system, inputs.get("object_id"))
    ref = envelope.get("knowledge_ref")
    if isinstance(ref, dict) and ref.get("key"):
        items.extend(_pin_existing(system, ref["key"]))
    manifest_id = None
    if items:
        manifest_id = system.governance.create_manifest(
            actor="orchestrator",
            task_id=message["task_id"],
            as_of=system.clock.now(),
            items=items,
            models=[{"name": "aqe", "role": "calcul"}],
            methods=[{"method_id": envelope["method_id"], "version": envelope["method_version"]}],
        )
        record["manifest_id"] = manifest_id
    response = None
    if "result" in envelope:
        keys = [ref["key"]] if isinstance(ref, dict) and ref.get("key") else []
        if keys:
            response = render(
                system.knowledge,
                citations=keys,
                actor="orchestrator",
                template="quantitative",
                envelopes=[envelope],
            )
    else:
        cause = (envelope.get("error") or {}).get("cause") or ""
        response = {
            "citations": [],
            "warnings": [cause] if cause else [],
            "html": (
                "<!DOCTYPE html><html lang=\"fr\"><body>"
                "<p>Resultat non identifie. Aucun chiffre invente.</p>"
                f"<p>{cause}</p></body></html>"
            ),
            "figures": [],
            "template": "quantitative",
        }
    result = {
        "task": record,
        "decision": "computed" if "result" in envelope else "unidentified",
        "envelope": envelope,
        "check": check,
    }
    if response is not None:
        result["response"] = response
    if manifest_id is not None:
        result["manifest_id"] = manifest_id
    if not check.get("accepted") and "result" in envelope:
        result["decision"] = "blocked"
        record["status"] = "blocked"
    return _orchestrator_payload(result)


def _pin_existing(system, object_id) -> list:
    if not isinstance(object_id, str) or not object_id:
        return []
    record = system.governance.objects.get(object_id)
    if record is None:
        return []
    return [{"id": object_id, "version": record["version_label"], "module": record["module"]}]

