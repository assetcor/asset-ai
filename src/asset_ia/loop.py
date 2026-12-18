"""Circuit interne. Une tâche entre, une enveloppe sort. Aucun fournisseur externe."""

from __future__ import annotations

from typing import Optional

from asset_ia.akb.knowledge.interface import dispatch as dispatch_knowledge
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.interface import dispatch as dispatch_library
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.contracts import validate
from asset_ia.response.render import render
from asset_ia.aqe.engine import Engine
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.forecasts import dispatch as dispatch_forecast
from asset_ia.governance.skills import MESSAGE_SKILLS, begin_skill_run, install_catalog
from asset_ia.governance.store import Governance
from asset_ia.governance.watch import Watch
from asset_ia.ids import new_object_id
from asset_ia.messages import accept, build_message
from asset_ia.orchestrator import answer_compute, answer_concept, classify, frame_research
from asset_ia.investigation.desk import Investigation
from asset_ia.investigation.interface import dispatch as dispatch_investigation
from asset_ia.source_data.interface import dispatch as dispatch_source_data
from asset_ia.source_data.store import SourceData
from asset_ia.validation.check import run_check

INVESTIGATION_MESSAGES = frozenset(
    {
        "investigation.plan.create",
        "investigation.complete",
    }
)
KNOWLEDGE_MESSAGES = frozenset(
    {
        "knowledge.get",
        "knowledge.search",
        "knowledge.propose",
        "knowledge.review.assign",
        "knowledge.review.decision",
        "knowledge.contest",
        "knowledge.revalidation.alert",
        "knowledge.deprecate",
        "knowledge.metrics",
        "knowledge.surveillance.tick",
    }
)
LIBRARY_MESSAGES = frozenset(
    {
        "library.search.request",
        "library.document.register",
        "library.study.register",
        "library.relation.propose",
        "library.retraction.alert",
        "library.validation.request",
    }
)


class AssetIA:
    def __init__(
        self,
        clock: Optional[Clock] = None,
        library: Optional[ResearchLibrary] = None,
        knowledge: Optional[CoreKnowledge] = None,
        source_data: Optional[SourceData] = None,
        allow_test_sources: bool = True,
    ) -> None:
        if knowledge is not None:
            self.governance = knowledge.governance
            self.clock = self.governance.clock
        elif library is not None:
            self.governance = library.governance
            self.clock = self.governance.clock
        elif source_data is not None:
            self.governance = source_data.governance
            self.clock = self.governance.clock
        else:
            self.clock = clock or Clock()
            self.governance = Governance(self.clock, allow_test_sources=allow_test_sources)
        self.library = library
        self.knowledge = knowledge
        self.source_data = source_data or SourceData(self.governance)
        self.investigation = Investigation(library, knowledge) if library is not None else None
        self.engine = Engine(
            self.governance,
            knowledge=knowledge,
            source_data=self.source_data,
        )
        self.watch = Watch(self.governance)
        self.tasks = {}
        install_catalog(self.governance)

    def run_knowledge_surveillance(self) -> dict:
        if self.knowledge is None:
            raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
        return self.watch.run_knowledge_metrics(self.knowledge)

    def handle(self, message: dict) -> dict:
        accept(message)
        kind = message["message_type"]
        task_id = message["task_id"]
        run_id = None
        skill_id = MESSAGE_SKILLS.get(kind)
        if skill_id:
            run_id = begin_skill_run(
                self.governance,
                task_id=task_id,
                skill_id=skill_id,
                component=message["sender"],
            )
        if kind in INVESTIGATION_MESSAGES:
            if self.investigation is None:
                raise AssetError(PRECONDITION_FAILED, "investigation non attachée")
            return self._with_run(dispatch_investigation(self.investigation, message), run_id)
        if kind in LIBRARY_MESSAGES:
            if self.library is None:
                raise AssetError(PRECONDITION_FAILED, "library non attachée")
            return self._with_run(dispatch_library(self.library, message), run_id)
        if kind in KNOWLEDGE_MESSAGES:
            if self.knowledge is None:
                raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
            return self._with_run(dispatch_knowledge(self.knowledge, message), run_id)
        if kind == "response.render.request":
            if self.knowledge is None:
                raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
            if message["sender"] not in {"response", "orchestrator"}:
                raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")
            validate("response_render_request.v1.json", message["payload"])
            rendered = render(
                self.knowledge,
                citations=message["payload"]["citations"],
                actor="response",
                template=message["payload"].get("template") or "concept",
                envelopes=message["payload"].get("envelopes"),
                claims=message["payload"].get("claims"),
            )
            validate("response_render_result.v1.json", rendered)
            return self._reply(message, "response.render.result", rendered, run_id=run_id)
        if kind == "validation.check.request":
            if message["sender"] not in {
                "validation",
                "orchestrator",
                "investigation",
                "response",
            }:
                raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour ce message")
            validate("validation_check_request.v1.json", message["payload"])
            report = run_check(
                envelope=message["payload"].get("envelope"),
                item_id=message["payload"].get("item_id"),
                citation=message["payload"].get("citation"),
                reviewer=message["payload"].get("reviewer"),
                knowledge=self.knowledge,
                library=self.library,
                controls=message["payload"].get("controls"),
            )
            validate("library_validation_result.v1.json", report)
            return self._reply(message, "validation.check.result", report, run_id=run_id)
        if kind == "sourcedata.dataset.request":
            return self._with_run(dispatch_source_data(self.source_data, message), run_id)
        if kind == "orchestrator.task.create":
            return self._create_task(message)
        if kind == "orchestrator.task.status":
            return self._status(message)
        if kind == "aqe.compute.request":
            return self._compute(message)
        if kind in {"gov.forecast.record", "gov.forecast.outcome"}:
            return self._with_run(
                dispatch_forecast(self.governance, message, source_data=self.source_data),
                run_id,
            )
        raise AssetError(PRECONDITION_FAILED, f"message connu mais non aiguillé : {kind}")

    def _with_run(self, reply: dict, run_id: Optional[str]) -> dict:
        if run_id is None or reply.get("run_id"):
            return reply
        attached = dict(reply)
        attached["run_id"] = run_id
        return attached

    def _reply(self, message: dict, message_type: str, payload: dict, run_id: Optional[str] = None) -> dict:
        return build_message(
            message_type=message_type,
            message_id=new_object_id("msg-", now=self.clock.now()),
            task_id=message["task_id"],
            sent_at=iso_utc(self.clock.now()),
            sender="orchestrator",
            payload=payload,
            run_id=run_id,
        )

    def _create_task(self, message: dict) -> dict:
        task_id = message["task_id"]
        payload = message.get("payload") or {}
        kind = classify(payload)
        record = {
            "task_id": task_id,
            "status": "created",
            "mode": payload.get("mode") or "automatique",
            "kind": kind,
        }
        self.tasks[task_id] = record
        envelope = None
        if kind == "concept":
            if self.knowledge is None:
                raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
            return self._reply(
                message,
                "orchestrator.task.status",
                answer_concept(self, message, record),
                run_id=record.get("run_id"),
            )
        if kind == "research":
            return self._reply(
                message,
                "orchestrator.task.status",
                frame_research(self, message, record),
                run_id=record.get("run_id"),
            )
        if kind == "compute":
            return self._reply(
                message,
                "orchestrator.task.status",
                answer_compute(self, message, record),
                run_id=record.get("run_id"),
            )
        if kind == "pilot_hicp_surveillance":
            from asset_ia.product.hicp_pilot import orchestrator_hicp_surveillance

            return self._reply(
                message,
                "orchestrator.task.status",
                orchestrator_hicp_surveillance(self, message, record),
                run_id=record.get("run_id"),
            )
        return self._reply(
            message,
            "orchestrator.task.status",
            {"task": record, "envelope": envelope},
            run_id=record.get("run_id"),
        )

    def _status(self, message: dict) -> dict:
        task = self.tasks.get(message["task_id"])
        if task is None:
            raise AssetError(PRECONDITION_FAILED, "tâche inconnue")
        return self._reply(message, "orchestrator.task.status", {"task": task})

    def _compute(self, message: dict) -> dict:
        payload = message.get("payload") or {}
        inputs = payload.get("inputs")
        if not isinstance(inputs, dict):
            raise AssetError(PRECONDITION_FAILED, "aqe.compute.request exige inputs")
        data_class = payload.get("data_class") or "public"
        if payload.get("question_kind") and not payload.get("method_id"):
            envelope = self.engine.dispatch(
                question_kind=payload["question_kind"],
                task_id=message["task_id"],
                inputs=inputs,
                data_class=data_class,
            )
        elif payload.get("method_id"):
            envelope = self.engine.compute(
                method_id=payload["method_id"],
                task_id=message["task_id"],
                inputs=inputs,
                data_class=data_class,
            )
        else:
            raise AssetError(
                PRECONDITION_FAILED,
                "aqe.compute.request exige method_id ou question_kind",
            )
        return self._reply(
            message,
            "aqe.compute.result",
            {"envelope": envelope},
            run_id=envelope["run_id"],
        )
