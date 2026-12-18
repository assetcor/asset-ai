"""S9.5 — archive immuable, fiches proposées, pas de validation."""

from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.loop import AssetIA
from asset_ia.product.archive import REX_KEY, archive_draft, replay
from asset_ia.product.parcours_c import FICHE_KEY, run_draft
from asset_ia.product.review_dossier import prepare_dossier


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def _system(tmp_path: Path):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    return AssetIA(library=library, knowledge=knowledge)


def test_archive_pins_manifest_and_does_not_validate(tmp_path):
    system = _system(tmp_path)
    draft = run_draft(system)
    dossier = prepare_dossier(system, draft)
    archived = archive_draft(system, draft, dossier)
    assert archived["publication"] == "interne_brouillon"
    assert archived["html_hash"]
    manifest = system.governance.manifests[archived["manifest_id"]]
    pinned = {item["id"] for item in manifest["items"]}
    assert draft["study_id"] in pinned
    assert FICHE_KEY in pinned
    assert system.knowledge.items[FICHE_KEY]["status"] == "under_review"
    assert system.knowledge.items[REX_KEY]["status"] == "candidate"
    assert system.library.studies[draft["study_id"]]["validation_status"] != "validee"
    replayed = replay(system, archived["manifest_id"])
    assert replayed["html_hash"] == archived["html_hash"]
    assert draft["study_id"] in replayed["object_ids"]


def test_archive_is_immutable(tmp_path):
    system = _system(tmp_path)
    draft = run_draft(system)
    dossier = prepare_dossier(system, draft)
    first = archive_draft(system, draft, dossier)
    try:
        archive_draft(system, draft, dossier)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("archive écrasée")
    try:
        system.governance.report_archives[first["manifest_id"]]["html"] = "x"
        replay(system, first["manifest_id"])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("archive altérée rejouée")
