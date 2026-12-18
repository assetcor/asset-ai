"""S9.3 — parcours C sur l'exemple du guide, jeu de test. Pas un rapport client."""

from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import AMBIGUOUS_INPUT, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.product.gaps import load_theme
from asset_ia.product.parcours_c import GUIDE_QUESTION, run_draft


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def _system(tmp_path: Path):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    return AssetIA(library=library, knowledge=knowledge)


def test_question_without_parcours_still_asks_for_key():
    system = AssetIA(Clock(START))
    incoming = build_message(
        message_type="orchestrator.task.create",
        message_id=new_object_id("msg-", now=START),
        task_id=new_object_id("task-", now=START),
        sent_at="2026-11-18T10:00:00Z",
        sender="interface",
        payload={"question": GUIDE_QUESTION, "mode": "premium"},
    )
    try:
        system.handle(incoming)
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
    else:
        raise AssertionError("question seule acceptée")


def test_parcours_c_draft_uses_envelope_and_reports_anomalies(tmp_path):
    system = _system(tmp_path)
    draft = run_draft(system)
    assert draft["question"] == GUIDE_QUESTION
    assert system.library.studies[draft["study_id"]]["validation_status"] == "terminee"
    assert system.knowledge.items[draft["fiche_key"]]["status"] == "candidate"
    assert "non validée" in draft["html"]
    figure = draft["figures"][0]["value"]
    assert figure == draft["envelope"]["result"]["value"]
    assert draft["claims"] == [figure]
    assert load_theme()["family"] == "B"
    expected = {
        "premium_no_model",
        "no_live_http",
        "no_causal_estimate",
        "candidate_not_fact",
        "human_review_pending",
        "coverage_empty",
    }
    assert expected <= set(draft["anomalies"])
    assert all(item["accepted"] for item in draft["checks"])
