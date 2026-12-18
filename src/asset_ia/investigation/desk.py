"""Asset Investigation. Plan avant collecte ; recherche contradictoire (LB-21)."""

from __future__ import annotations

from typing import Optional

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.relations import propose_relation
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.studies import create_study, set_study_status
from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.access import can_write
from asset_ia.ids import new_object_id, require_id


class Investigation:
    def __init__(
        self,
        library: ResearchLibrary,
        knowledge: Optional[CoreKnowledge] = None,
    ) -> None:
        self.library = library
        self.knowledge = knowledge
        self.plans = {}

    def create_plan(self, *, actor: str, **fields) -> dict:
        if actor != "investigation":
            raise AssetError(PRECONDITION_FAILED, "seul l'investigation enregistre un plan")
        question = fields.get("question")
        objective = fields.get("objective")
        if not question or not objective:
            raise AssetError(INPUT_INVALID, "question et objectif du plan obligatoires")
        contradiction = fields.get("contradiction")
        if not isinstance(contradiction, dict) or not str(contradiction.get("query") or "").strip():
            raise AssetError(
                PRECONDITION_FAILED,
                "plan refusé : volet contradictoire obligatoire",
            )
        sources = fields.get("sources")
        terms = fields.get("terms")
        if not isinstance(sources, list) or not sources:
            raise AssetError(INPUT_INVALID, "sources visées obligatoires")
        if not isinstance(terms, list) or not terms:
            raise AssetError(INPUT_INVALID, "termes de recherche obligatoires")
        plan_id = new_object_id("ipl-", now=self.library.governance.clock.now())
        if not can_write(actor, plan_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        now = self.library.governance.clock.now()
        self.library.governance.register_object(
            actor=actor,
            object_id=plan_id,
            object_type="research_plan",
            data_class="interne",
            provenance={"author": actor},
            version_label="1",
        )
        record = {
            "plan_id": plan_id,
            "question": question,
            "objective": objective,
            "sources": list(sources),
            "terms": list(terms),
            "inclusion": fields.get("inclusion") or "",
            "exclusion": fields.get("exclusion") or "",
            "contradiction": {
                "query": contradiction["query"].strip(),
                "sources": list(contradiction.get("sources") or sources),
            },
            "plan_date": now.date().isoformat(),
            "created_at": iso_utc(now),
        }
        self.plans[plan_id] = record
        self.library.governance.journal.append(
            actor=actor,
            action="investigation.plan",
            object_id=plan_id,
            details={"contradiction": record["contradiction"]["query"]},
        )
        return dict(record)

    def complete(self, *, actor: str, plan_id: str, study: dict, relations=None, fiches=None) -> dict:
        if actor != "investigation":
            raise AssetError(PRECONDITION_FAILED, "seul l'investigation clôt une recherche")
        require_id(plan_id, "ipl-")
        plan = self.plans.get(plan_id)
        if plan is None:
            raise AssetError(PRECONDITION_FAILED, "plan de recherche inconnu")
        if not isinstance(study, dict):
            raise AssetError(INPUT_INVALID, "étude obligatoire")
        evidence = dict(study.get("evidence") or {})
        evidence["plan_id"] = plan_id
        if evidence.get("plan_date") != plan["plan_date"]:
            evidence["plan_date"] = plan["plan_date"]
        counters = list(evidence.get("counter_arguments") or [])
        if not any(item.get("query") == plan["contradiction"]["query"] for item in counters if isinstance(item, dict)):
            counters.append(
                {"query": plan["contradiction"]["query"], "hits": 0, "source": "plan"}
            )
        evidence["counter_arguments"] = counters
        payload = dict(study)
        payload["evidence"] = evidence
        stored = create_study(self.library, actor=actor, **payload)
        set_study_status(self.library, stored["study_id"], actor=actor, status="terminee")
        for item in relations or []:
            propose_relation(self.library, actor=actor, **item)
        for fiche in fiches or []:
            if self.knowledge is None:
                raise AssetError(PRECONDITION_FAILED, "knowledge non attaché")
            created = self.knowledge.create_item(actor=actor, **fiche)
            self.knowledge.attach_evidence(
                created["canonical_key"],
                actor=actor,
                evidence_kind="etude_interne",
                target_id=stored["study_id"],
                target_version=stored["version_label"],
                role="soutient",
            )
        return dict(self.library.studies[stored["study_id"]])
