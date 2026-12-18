from datetime import datetime, timezone

import pytest

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.source_data.store import SourceData


def _stack():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution",
        title_en="Contribution",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
        status="candidate",
    )
    return knowledge, source


def _series(source: SourceData) -> dict:
    return source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_ctr/M/PC_PNT/NRG/EA",
        unit="PC_PNT",
        frequency="M",
        as_of="2026-11-25T08:00:53Z",
        observations=[{"period": "2026-09-01", "value": "1.72"}],
    )


def test_a_deposited_snapshot_resolves_and_the_fiche_stays_candidate():
    knowledge, source = _stack()
    snapshot = _series(source)
    evidence = knowledge.attach_evidence(
        "ck.inflation.contribution_to_hicp",
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    assert evidence["target_version"] == snapshot["content_hash"]
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"


def test_a_dataset_link_without_source_data_is_refused():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    knowledge = CoreKnowledge(governance)
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution",
        title_en="Contribution",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
        status="candidate",
    )
    with pytest.raises(AssetError) as error:
        knowledge.attach_evidence(
            "ck.inflation.contribution_to_hicp",
            actor="investigation",
            evidence_kind="jeu_de_donnees",
            target_id="sds-20261125-0001",
            target_version="abc",
            role="calcul",
        )
    assert error.value.code == PRECONDITION_FAILED


def test_a_changed_hash_is_refused_on_restore():
    knowledge, source = _stack()
    snapshot = _series(source)
    other_governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(other_governance)
    other = SourceData(other_governance)
    record = dict(snapshot)
    record["content_hash"] = "0" * 64
    with pytest.raises(AssetError) as error:
        other.restore_deposited(actor="source_data", record=record)
    assert error.value.code == PRECONDITION_FAILED
    restored = other.restore_deposited(actor="source_data", record=snapshot)
    assert restored["content_hash"] == snapshot["content_hash"]
    knowledge.source_data = other
    evidence = knowledge.attach_evidence(
        "ck.inflation.contribution_to_hicp",
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=restored["snapshot_id"],
        target_version=restored["content_hash"],
        role="calcul",
    )
    assert evidence["evidence_kind"] == "jeu_de_donnees"
