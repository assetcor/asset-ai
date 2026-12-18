"""Registre des skills du dépôt. M4 9.3–9.5. GV-21 : procédure et références, pas de copie."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import repo_root
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance

RUNTIME_SKILLS = (
    {
        "skill_id": "skill.plan_recherche",
        "version_label": "1",
        "purpose": "Plan de recherche daté, recherche contradictoire obligatoire",
        "audience": "agent_runtime",
        "folder": "plan_recherche",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module2_Research_Library.md",),
        "tests": ("tests/test_s77_skills.py", "tests/test_investigation.py"),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.ingestion_document",
        "version_label": "1",
        "purpose": "Enregistrement d'un document avec licence et source du registre",
        "audience": "agent_runtime",
        "folder": "ingestion_document",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module2_Research_Library.md",),
        "tests": ("tests/test_s77_skills.py", "tests/test_library_interface.py"),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.enregistrement_etude",
        "version_label": "1",
        "purpose": "Étude interne avec preuves et enveloppes AQE, statut terminee",
        "audience": "agent_runtime",
        "folder": "enregistrement_etude",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module2_Research_Library.md",),
        "tests": ("tests/test_s77_skills.py", "tests/test_library_studies.py"),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.proposition_fiche",
        "version_label": "1",
        "purpose": "Fiche candidate par type, preuves versionnées, sans validated",
        "audience": "agent_runtime",
        "folder": "proposition_fiche",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module3_Core_Knowledge.md",),
        "tests": ("tests/test_s77_skills.py", "tests/test_knowledge_workflow.py"),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.revue_fiche",
        "version_label": "1",
        "purpose": "Checklist des sept critères pour un relecteur humain",
        "audience": "agent_runtime",
        "folder": "revue_fiche",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module3_Core_Knowledge.md",),
        "tests": ("tests/test_s77_skills.py", "tests/test_knowledge_workflow.py"),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.lecture_rapport_asset_play",
        "version_label": "1",
        "purpose": "Lecture d'un rapport Play : niveaux, protocole, lecture interdite",
        "audience": "agent_runtime",
        "folder": "lecture_rapport_asset_play",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module1_Asset_Play_Reports.md",),
        "tests": ("tests/test_s77_skills.py",),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.restitution",
        "version_label": "1",
        "purpose": "Restitution avec citations, statut, version ; chiffres hors enveloppe refusés",
        "audience": "agent_runtime",
        "folder": "restitution",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module3_Core_Knowledge.md",),
        "tests": ("tests/test_s77_skills.py", "tests/test_response_render.py"),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.migration_base",
        "version_label": "1",
        "purpose": "Migration SQL nouvelle, RLS, sans modifier une migration posée",
        "audience": "ia_de_code",
        "folder": "migration_base",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module4_Governance_Indexing.md",),
        "tests": ("tests/test_governance.py",),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.nouvel_adaptateur_source",
        "version_label": "2",
        "purpose": "Ajouter une source : registre, limites, test de santé",
        "audience": "ia_de_code",
        "folder": "nouvel_adaptateur_source",
        "owner": "porteur",
        "references": ("docs/specs/AKB_Module2_Research_Library.md",),
        "tests": ("tests/test_library_interface.py",),
        "allowed_tools": (),
    },
    {
        "skill_id": "skill.nouvelle_methode_aqe",
        "version_label": "1",
        "purpose": "Ajouter une méthode AQE : tests de référence, enveloppe, registre",
        "audience": "ia_de_code",
        "folder": "nouvelle_methode_aqe",
        "owner": "porteur",
        "references": ("docs/specs/AQE_Catalogue_de_reference.md",),
        "tests": ("tests/test_s77_skills.py",),
        "allowed_tools": (),
    },
)

MESSAGE_SKILLS = {
    "investigation.plan.create": "skill.plan_recherche",
    "investigation.complete": "skill.enregistrement_etude",
    "library.document.register": "skill.ingestion_document",
    "library.study.register": "skill.enregistrement_etude",
    "knowledge.propose": "skill.proposition_fiche",
    "knowledge.review.assign": "skill.revue_fiche",
    "knowledge.review.decision": "skill.revue_fiche",
    "response.render.request": "skill.restitution",
}


def skill_path(skill_id: str) -> Path:
    for spec in RUNTIME_SKILLS:
        if spec["skill_id"] == skill_id:
            return repo_root() / "agents" / "skills" / spec["folder"] / "SKILL.md"
    raise AssetError(PRECONDITION_FAILED, f"skill absent du catalogue : {skill_id}")


def catalog_entry(skill_id: str) -> dict:
    for spec in RUNTIME_SKILLS:
        if spec["skill_id"] == skill_id:
            return spec
    raise AssetError(PRECONDITION_FAILED, f"skill absent du catalogue : {skill_id}")


def install_catalog(gov: Governance) -> list:
    installed = []
    for spec in RUNTIME_SKILLS:
        key = (spec["skill_id"], spec["version_label"])
        path = skill_path(spec["skill_id"])
        if key in gov.skills:
            gov.verify_skill(spec["skill_id"], spec["version_label"])
            installed.append(gov.skills[key])
            continue
        record = gov.register_skill(
            actor="orchestrator",
            skill_id=spec["skill_id"],
            version_label=spec["version_label"],
            purpose=spec["purpose"],
            audience=spec["audience"],
            path=path,
            owner=spec["owner"],
            allowed_tools=spec["allowed_tools"],
            references=spec["references"],
            tests=spec["tests"],
            status="actif",
        )
        installed.append(record)
    return installed


def begin_skill_run(gov: Governance, *, task_id: str, skill_id: str, component: str) -> str:
    spec = catalog_entry(skill_id)
    install_catalog(gov)
    gov.verify_skill(skill_id, spec["version_label"])
    return gov.start_run(
        actor="orchestrator",
        task_id=task_id,
        component=component,
        inputs=[],
        skill_id=skill_id,
        skill_version=spec["version_label"],
    )


def read_play_report(gov: Governance, *, task_id: str) -> str:
    return begin_skill_run(
        gov,
        task_id=task_id,
        skill_id="skill.lecture_rapport_asset_play",
        component="response",
    )
