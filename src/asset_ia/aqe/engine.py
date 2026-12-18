"""Moteur AQE. Catalogue A.4–A.6 ; guide, partie 5.4.

Le routage est déterministe : la méthode est celle demandée, si elle
est au registre et si ses préconditions passent. Un modèle de langage
ne calcule pas.
"""

from __future__ import annotations

from typing import Optional

from asset_ia.aqe.f19.confidence import assess
from asset_ia.aqe.knowledge_bind import bind_knowledge
from asset_ia.aqe.pipeline import plan
from asset_ia.aqe.registry import MethodRegistry, default_registry
from asset_ia.aqe.spec import MethodSpec
from asset_ia.envelope import build_envelope
from asset_ia.errors import AssetError, INPUT_INVALID, PRECONDITION_FAILED
from asset_ia.governance.store import Governance
from asset_ia.ids import require_id
from asset_ia.validation.check import run_check
from asset_ia.values import freeze, reject_floats


def _inputs_used(inputs: dict, source_data=None) -> list:
    object_id = inputs.get("object_id")
    version = inputs.get("version") or "0"
    as_of = inputs.get("as_of")
    if not object_id or not as_of:
        raise AssetError(INPUT_INVALID, "chaque entrée AQE exige object_id et as_of")
    require_id(object_id)
    used = {"object_id": object_id, "version": version, "as_of": as_of}
    if inputs.get("source"):
        used["source"] = inputs["source"]
    if inputs.get("hash"):
        used["hash"] = inputs["hash"]
    if source_data is not None and str(object_id).startswith("sds-"):
        snap = source_data.get_snapshot(object_id)
        if snap["as_of"] != as_of:
            raise AssetError(
                PRECONDITION_FAILED,
                "millésime distinct de l'instantané Source Data (T-04)",
            )
        used["hash"] = snap["content_hash"]
        used["source"] = snap["source_id"]
        used["version"] = snap.get("dataset_id") or version
    return [used]


def _failed_precondition(spec: MethodSpec, inputs: dict):
    for item in spec.preconditions:
        if item.blocking and not item.check(inputs):
            return item
    return None


class Engine:
    def __init__(
        self,
        governance: Optional[Governance] = None,
        registry: Optional[MethodRegistry] = None,
        knowledge=None,
        source_data=None,
    ) -> None:
        self.governance = governance or Governance()
        self.registry = registry or default_registry()
        self.knowledge = knowledge
        self.source_data = source_data

    def dispatch(
        self,
        *,
        question_kind: str,
        task_id: str,
        inputs: dict,
        data_class: str = "public",
    ) -> dict:
        route_plan = plan(question_kind, inputs, self.registry, knowledge=self.knowledge)
        payload = dict(inputs)
        if question_kind == "indice_prix" and not payload.get("formula"):
            from asset_ia.aqe.pipeline import _select_index_formula

            inferred = _select_index_formula(payload)
            if inferred:
                payload["formula"] = inferred
        envelope = self.compute(
            method_id=route_plan.spec.method_id,
            task_id=task_id,
            inputs=payload,
            data_class=data_class,
        )
        envelope["alternatives"] = [
            {"method_id": item["method_id"], "reason": item["reason"]}
            for item in route_plan.discarded
        ] + list(envelope.get("alternatives") or [])
        check = run_check(envelope=envelope)
        envelope["trace"] = list(envelope.get("trace") or []) + [
            {"step": "3", "fiches": [dict(row) for row in route_plan.fiches_read]},
            {
                "step": "5",
                "discarded": [
                    {"method_id": item["method_id"], "reason": item["reason"]}
                    for item in route_plan.discarded
                ],
            },
            {"step": "11", "accepted": check["accepted"]},
            {"question_kind": route_plan.question_kind, "selected": route_plan.spec.method_id},
        ]
        return envelope

    def compute(self, *, method_id: str, task_id: str, inputs: dict, data_class: str = "public") -> dict:
        require_id(task_id, "task-")
        used = _inputs_used(inputs, self.source_data)
        spec = self.registry.get(method_id)
        bound = bind_knowledge(
            self.knowledge,
            spec.method_id,
            spec.method_version,
            as_of=inputs.get("as_of"),
            registry=self.registry,
        )
        run_id = self.governance.start_run(
            actor="aqe",
            task_id=task_id,
            component="aqe",
            inputs=[item["object_id"] for item in used],
            skill_id="skill.nouvelle_methode_aqe",
            skill_version=spec.method_version,
            model=None,
        )
        try:
            envelope = self._run(
                spec,
                run_id=run_id,
                task_id=task_id,
                inputs=inputs,
                used=used,
                data_class=data_class,
                bound=bound,
            )
        except AssetError as error:
            envelope = self._error_envelope(
                spec,
                run_id=run_id,
                task_id=task_id,
                used=used,
                data_class=data_class,
                error=error,
                bound=bound,
            )
            self.governance.finish_run(
                run_id,
                actor="aqe",
                status="failed",
                error_code=error.code,
                outputs=[],
            )
            return envelope
        status = "succeeded" if "result" in envelope else "failed"
        self.governance.finish_run(
            run_id,
            actor="aqe",
            status=status,
            error_code=None if status == "succeeded" else envelope["error"]["code"],
            outputs=[],
        )
        return envelope

    def _run(self, spec, *, run_id, task_id, inputs, used, data_class, bound) -> dict:
        if bound.get("block") is not None:
            return self._error_envelope(
                spec,
                run_id=run_id,
                task_id=task_id,
                used=used,
                data_class=data_class,
                error=bound["block"],
                bound=bound,
            )
        failed = _failed_precondition(spec, inputs)
        if failed is not None:
            error = AssetError(failed.failure_code, failed.description, failed.alternative or None)
            return self._error_envelope(
                spec,
                run_id=run_id,
                task_id=task_id,
                used=used,
                data_class=data_class,
                error=error,
                checks=[{"check_id": failed.test_id, "outcome": "failed"}],
                bound=bound,
            )
        raw = spec.compute(inputs)
        reject_floats(raw, "result")
        warnings = []
        if isinstance(raw, dict) and isinstance(raw.get("warnings"), list):
            warnings = [str(item) for item in raw.pop("warnings")]
        warnings.extend(bound.get("warnings") or [])
        result = freeze(raw)
        trace = []
        if "seed" in inputs and inputs["seed"] not in (None, ""):
            trace.append({"seed": str(inputs["seed"])})
        checks = [{"check_id": item.test_id, "outcome": "passed"} for item in spec.preconditions]
        n = raw.get("n") if isinstance(raw, dict) else None
        confidence = assess(
            inputs,
            n=n,
            checks_failed=False,
            method_spread=inputs.get("method_spread"),
        )
        robustness = {}
        if isinstance(raw, dict) and raw.get("sensitivity_beta") is not None:
            robustness = {"local": {"beta": raw.get("sensitivity_beta")}}
        return build_envelope(
            method_id=spec.method_id,
            method_version=spec.method_version,
            inputs_used=used,
            assumptions=list(bound.get("assumptions") or []),
            checks=checks,
            warnings=warnings,
            limitations=_merge_text(spec.limitations, bound.get("limitations")),
            alternatives=_merge_alts(spec.alternatives, bound.get("alternatives")),
            robustness=robustness,
            confidence_status=confidence,
            run_id=run_id,
            task_id=task_id,
            data_class=data_class,
            result=result,
            trace=trace or None,
            knowledge_ref=bound.get("knowledge_ref"),
            parameters_used=bound.get("parameters_used"),
        )

    def _error_envelope(
        self, spec, *, run_id, task_id, used, data_class, error: AssetError, checks=None, bound=None
    ) -> dict:
        attached = bound or {}
        warnings = list(attached.get("warnings") or [])
        return build_envelope(
            method_id=spec.method_id,
            method_version=spec.method_version,
            inputs_used=used,
            assumptions=list(attached.get("assumptions") or []),
            checks=checks or [],
            warnings=warnings,
            limitations=_merge_text(spec.limitations, attached.get("limitations")),
            alternatives=_merge_alts(spec.alternatives, attached.get("alternatives")),
            robustness={},
            confidence_status={"status": "non_calculable", "components": {}},
            run_id=run_id,
            task_id=task_id,
            data_class=data_class,
            error=error.to_object(),
            knowledge_ref=attached.get("knowledge_ref"),
            parameters_used=attached.get("parameters_used"),
        )


def _merge_text(base, extra) -> list:
    rows = [str(item) for item in list(base or [])]
    for item in extra or []:
        text = str(item)
        if text not in rows:
            rows.append(text)
    return rows


def _merge_alts(base, extra) -> list:
    rows = [dict(item) for item in list(base or [])]
    seen = {(item.get("method_id"), item.get("reason")) for item in rows}
    for item in extra or []:
        key = (item.get("method_id"), item.get("reason"))
        if key in seen:
            continue
        seen.add(key)
        rows.append(dict(item))
    return rows
