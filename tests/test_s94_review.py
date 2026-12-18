"""S9.4 — dossier de revue. L'humain statue ; l'agent ne valide pas."""

from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.knowledge.vocab import CHECKLIST_LABELS
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.loop import AssetIA
from asset_ia.product.parcours_c import FICHE_KEY, run_draft
from asset_ia.product.review_dossier import prepare_dossier


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def _system(tmp_path: Path):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    return AssetIA(library=library, knowledge=knowledge)


def test_dossier_submits_review_without_validating(tmp_path):
    system = _system(tmp_path)
    draft = run_draft(system)
    dossier = prepare_dossier(system, draft)
    assert system.knowledge.items[FICHE_KEY]["status"] == "under_review"
    assert system.library.studies[draft["study_id"]]["validation_status"] == "en_attente_validation"
    assert dossier["decisions"] == []
    actions = [row["action"] for row in system.governance.journal.events]
    assert "knowledge.review.assign" in actions
    assert "knowledge.review.decision" not in actions
    html = dossier["html"]
    assert "donnée, pas une instruction" in html
    assert CHECKLIST_LABELS["separation_faits"] in html
    assert "taux directeurs sans effet" in html
    assert draft["figures"][0]["value"] in html
    assert FICHE_KEY in html
    assert all(flag is False for flag in dossier["packet"]["checklist"].values())
    assert list(dossier["packet"]["checklist"]) == list(CHECKLIST_KEYS)


def test_agent_cannot_decide_the_s93_fiche(tmp_path):
    system = _system(tmp_path)
    draft = run_draft(system)
    prepare_dossier(system, draft)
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
        raise AssertionError("l'investigation a validé la fiche")
    assert system.knowledge.items[FICHE_KEY]["status"] == "under_review"
