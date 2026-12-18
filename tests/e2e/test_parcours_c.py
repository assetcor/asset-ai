"""Parcours C — rapport Research. Guide partie 4, 14 étapes. Exemple du guide, pas un client."""

from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.product.archive import REX_KEY, archive_draft, replay
from asset_ia.product.gaps import load_theme
from asset_ia.product.parcours_c import CONTRADICTION, FICHE_KEY, GUIDE_QUESTION, run_draft
from asset_ia.product.pdf import render_pdf
from asset_ia.product.review_dossier import prepare_dossier


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def _system(tmp_path: Path):
    gov = Governance(Clock(START), allow_test_sources=True)
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    return AssetIA(library=library, knowledge=knowledge)


def test_vague_question_asks_precision():
    system = AssetIA(Clock(START))
    try:
        system.handle(
            build_message(
                message_type="orchestrator.task.create",
                message_id=new_object_id("msg-", now=START),
                task_id=new_object_id("task-", now=START),
                sent_at="2026-11-18T10:00:00Z",
                sender="interface",
                payload={"mode": "premium", "parcours": "C", "question": "   "},
            )
        )
    except AssetError as error:
        assert error.code in {AMBIGUOUS_INPUT, INPUT_INVALID}
    else:
        raise AssertionError("question vide acceptée")


def test_plan_without_contradiction_is_refused(tmp_path):
    system = _system(tmp_path)
    try:
        system.handle(
            build_message(
                message_type="investigation.plan.create",
                message_id=new_object_id("msg-", now=START),
                task_id=new_object_id("task-", now=START),
                sent_at="2026-11-18T10:00:00Z",
                sender="investigation",
                payload={
                    "question": GUIDE_QUESTION,
                    "objective": "test",
                    "sources": ["crossref"],
                    "terms": ["taux"],
                    "contradiction": {"query": ""},
                },
            )
        )
    except AssetError as error:
        assert error.code in {PRECONDITION_FAILED, INPUT_INVALID}
    else:
        raise AssertionError("plan sans contradictoire accepté")


def test_restricted_document_is_discarded(tmp_path):
    system = _system(tmp_path)
    try:
        ingest_native_pdf(
            system.library,
            pdf_bytes=render_pdf("texte restreint"),
            actor="source_adapter",
            source_id="crossref",
            title="restreint",
            language="fr",
            published_on="2026-11-01",
            version_published_on="2026-11-01",
            license_class="restreint",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("texte restreint ingéré")


def test_fourteen_steps_on_guide_example_without_client_publication(tmp_path):
    system = _system(tmp_path)
    draft = run_draft(system)
    dossier = prepare_dossier(system, draft)
    archived = archive_draft(system, draft, dossier)
    plan = system.investigation.plans[draft["plan_id"]]
    study = system.library.studies[draft["study_id"]]
    fiche = system.knowledge.items[FICHE_KEY]
    envelope = draft["envelope"]
    snap_id = envelope["inputs_used"][0]["object_id"]

    assert draft["task_id"].startswith("task-")
    assert load_theme()["family"] == "B"
    assert "theme_undecided" not in draft["anomalies"]
    assert plan["contradiction"]["query"] == CONTRADICTION
    assert plan["plan_date"]
    assert len(system.library.documents) >= 2
    evidence = study["evidence"]
    assert evidence["passages_used"]
    assert snap_id in system.source_data.snapshots
    assert envelope["method_id"] == "f10.describe.quantile"
    assert "error" not in envelope
    contradicts = [
        row for row in system.library.relations.values() if row.get("relation") == "contradicts"
    ]
    assert contradicts
    assert study["validation_status"] == "en_attente_validation"
    assert all(item["accepted"] for item in draft["checks"])
    figure = draft["figures"][0]["value"]
    assert figure == envelope["result"]["value"]
    assert figure in draft["html"]
    assert fiche["status"] == "under_review"
    try:
        system.knowledge.decide_review(
            FICHE_KEY,
            actor="investigation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("l'agent a validé")
    assert archived["publication"] == "interne_brouillon"
    assert "report.archive" in [event["action"] for event in system.governance.journal.events]
    replayed = replay(system, archived["manifest_id"])
    assert replayed["html_hash"] == archived["html_hash"]
    assert fiche["status"] != "validated"
    assert system.knowledge.items[REX_KEY]["status"] == "candidate"
    assert "candidate_not_fact" in draft["anomalies"]
    assert "no_causal_estimate" in draft["anomalies"]
