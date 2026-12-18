"""S7.7 — skills d'exécution, registre gov_skills, T-GV-15."""

from datetime import date, datetime, timezone

import pytest

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.governance.skills import RUNTIME_SKILLS, install_catalog, read_play_report, skill_path
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
S77 = (
    "skill.plan_recherche",
    "skill.ingestion_document",
    "skill.enregistrement_etude",
    "skill.proposition_fiche",
    "skill.revue_fiche",
    "skill.lecture_rapport_asset_play",
    "skill.restitution",
)


def _system():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    return AssetIA(library=library, knowledge=knowledge)


def _msg(system, message_type, payload, sender):
    return build_message(
        message_type=message_type,
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id=new_object_id("task-", now=system.clock.now()),
        sent_at="2026-11-18T10:00:00Z",
        sender=sender,
        payload=payload,
    )


def test_s77_skills_are_short_procedures_not_knowledge():
    for skill_id in S77:
        path = skill_path(skill_id)
        text = path.read_text(encoding="utf-8")
        assert text.count("\n") < 40
        assert "ck." in text
        assert "élasticité-prix de la demande" not in text.lower()
        assert "toutes choses égales" not in text.lower()


def test_catalog_installs_runtime_skills_and_records_hash():
    gov = Governance(Clock(START))
    installed = install_catalog(gov)
    assert set(S77) <= {item["skill_id"] for item in installed}
    for spec in RUNTIME_SKILLS:
        if spec["skill_id"] not in S77:
            continue
        gov.verify_skill(spec["skill_id"], spec["version_label"])
        record = gov.skills[(spec["skill_id"], spec["version_label"])]
        assert record["audience"] == "agent_runtime"
        assert record["status"] == "actif"
        assert record["tests"]


def test_tgv15_catalog_file_change_without_new_version_is_refused(tmp_path):
    gov = Governance(Clock(START))
    source = skill_path("skill.plan_recherche")
    copy = tmp_path / "SKILL.md"
    copy.write_bytes(source.read_bytes())
    gov.register_skill(
        actor="orchestrator",
        skill_id="skill.plan_recherche",
        version_label="1",
        purpose="Mener une recherche",
        audience="agent_runtime",
        path=copy,
        owner="porteur",
        tests=("tests/test_s77_skills.py",),
    )
    gov.verify_skill("skill.plan_recherche", "1")
    copy.write_bytes(b"procedure changee sans version\n")
    with pytest.raises(AssetError) as caught:
        gov.verify_skill("skill.plan_recherche", "1")
    assert caught.value.code == PRECONDITION_FAILED


def test_plan_execution_records_skill_version():
    system = _system()
    reply = system.handle(
        _msg(
            system,
            "investigation.plan.create",
            {
                "question": "effet des taux",
                "objective": "mesurer un effet",
                "sources": ["crossref"],
                "terms": ["taux"],
                "contradiction": {"query": "taux sans effet", "sources": ["crossref"]},
            },
            "investigation",
        )
    )
    run_id = reply["run_id"]
    run = system.governance.runs[run_id]
    assert run["skill_id"] == "skill.plan_recherche"
    assert run["skill_version"] == "1"


def test_restitution_execution_records_skill_version():
    system = _system()
    document = system.library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = system.knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Définition de test S7.7.",
    )
    system.knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    incoming = _msg(
        system,
        "response.render.request",
        {"citations": [item["canonical_key"]], "template": "concept"},
        "response",
    )
    reply = system.handle(incoming)
    run = system.governance.runs[reply["run_id"]]
    assert run["skill_id"] == "skill.restitution"
    assert run["skill_version"] == "1"


def test_lecture_rapport_records_skill_without_copying_play_levels_as_validated():
    gov = Governance(Clock(START))
    install_catalog(gov)
    run_id = read_play_report(gov, task_id="task-7701")
    run = gov.runs[run_id]
    assert run["skill_id"] == "skill.lecture_rapport_asset_play"
    text = skill_path("skill.lecture_rapport_asset_play").read_text(encoding="utf-8")
    assert "validated" not in text
    assert "etabli" in text
