from datetime import datetime, timezone

import pytest

from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance


def _knowledge(archive=None) -> CoreKnowledge:
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    knowledge = CoreKnowledge(governance, asset_play=archive)
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.play.aai_reference",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Rapport de référence",
        title_en="Reference report",
        statement="Un rapport Asset Play se cite par son empreinte.",
        limits="Le brouillon IPCH n'est pas un rapport Asset Play.",
        status="candidate",
    )
    return knowledge


def test_a_deposited_play_report_resolves_and_the_fiche_stays_candidate():
    archive = AssetPlayArchive()
    stored = archive.deposit(load_aai_v3())
    knowledge = _knowledge(archive)
    evidence = knowledge.attach_evidence(
        "ck.play.aai_reference",
        actor="investigation",
        evidence_kind="rapport_asset_play",
        target_id=stored["report_id"],
        target_version=stored["hash"],
        role="soutient",
    )
    assert evidence["target_version"] == stored["hash"]
    assert knowledge.items["ck.play.aai_reference"]["status"] == "candidate"


def test_a_play_link_without_an_archive_is_refused():
    knowledge = _knowledge()
    with pytest.raises(AssetError) as error:
        knowledge.attach_evidence(
            "ck.play.aai_reference",
            actor="investigation",
            evidence_kind="rapport_asset_play",
            target_id="apr-aai-20261021-v3",
            role="soutient",
        )
    assert error.value.code == PRECONDITION_FAILED


def test_a_play_link_with_another_hash_is_refused():
    archive = AssetPlayArchive()
    stored = archive.deposit(load_aai_v3())
    knowledge = _knowledge(archive)
    with pytest.raises(AssetError) as error:
        knowledge.attach_evidence(
            "ck.play.aai_reference",
            actor="investigation",
            evidence_kind="rapport_asset_play",
            target_id=stored["report_id"],
            target_version="0" * 64,
            role="soutient",
        )
    assert error.value.code == PRECONDITION_FAILED
