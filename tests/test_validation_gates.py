from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.validation.catalog import CONTROL_IDS
from test_library_pdf import render_pdf


START = datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)


def _system(tmp_path):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    stored = ingest_native_pdf(
        library,
        pdf_bytes=render_pdf("1. Results\neffet des taux directeurs\n"),
        actor="source_adapter",
        source_id="crossref",
        title="Fixture",
        language="fr",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )
    structure_version(library, stored["current_version_id"], actor="source_adapter")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Définition de test.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=stored["document_id"],
        target_version=stored["current_version_id"],
        role="definition",
    )
    return AssetIA(library=library, knowledge=knowledge), stored, item


def _msg(system, payload, sender="validation"):
    return build_message(
        message_type="validation.check.request",
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id="task-0041",
        sent_at=iso_utc(system.clock.now()),
        sender=sender,
        payload=payload,
    )


def test_t_lb_12_invented_citation_is_blocked_by_central_gate(tmp_path):
    system, _stored, _item = _system(tmp_path)
    reply = system.handle(
        _msg(
            system,
            {
                "controls": ["CK-LB-09", "CK-LB-10", "T-LB-12"],
                "citation": {
                    "passage_id": "doc-2026-000000-v1-p0001",
                    "quote": "Les taux n ont aucun effet.",
                },
            },
        )
    )
    assert reply["payload"]["accepted"] is False
    assert reply["payload"]["error"]["code"] == "PRECONDITION_FAILED"
    assert "CK-LB-09" in reply["payload"]["error"]["cause"]


def test_t_gv_16_proposer_cannot_pass_independence_gate(tmp_path):
    system, _stored, item = _system(tmp_path)
    reply = system.handle(
        _msg(
            system,
            {
                "item_id": item["canonical_key"],
                "reviewer": "investigation",
                "controls": ["KC-10", "T-GV-16"],
            },
            sender="investigation",
        )
    )
    assert reply["payload"]["accepted"] is False
    assert "T-GV-16" in reply["payload"]["error"]["cause"]
    assert system.knowledge.items[item["canonical_key"]]["status"] == "candidate"


def test_unknown_control_is_refused(tmp_path):
    system, _stored, _item = _system(tmp_path)
    try:
        system.handle(_msg(system, {"envelope": {"method_id": "x"}, "controls": ["FAKE-99"]}))
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "GV-43" in error.cause
        assert "FAKE-99" not in CONTROL_IDS
    else:
        raise AssertionError("contrôle hors catalogue accepté")
