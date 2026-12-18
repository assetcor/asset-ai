import json
from datetime import date, datetime, timezone

import pytest

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.governance import Governance
from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY, DECISION_PATH, load_dated_parametre_decision
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready, dated_fiche_status
from asset_ia.product.hicp_import import import_candidates, knowledge_payloads
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.product.hicp_pilot import (
    DATED_SNAPSHOT_LINKS,
    DATED_KEY as PILOT_DATED_KEY,
    _snapshot_targets,
    link_dated_primary_release,
)


def test_repo_dated_parametre_product_file_matches_contract():
    payload = json.loads(DECISION_PATH.read_text(encoding="utf-8"))
    validate("dated_parametre_ipch.v1.json", payload)
    block = dated_fiche_status()
    assert dated_fiche_parcours_ready() is block["import_ready"]


def test_load_rejects_expires_on_without_source(tmp_path):
    path = tmp_path / "dated_parametre_ipch.json"
    path.write_text(
        json.dumps(
            {
                "canonical_key": DATED_KEY,
                "expires_on": "2026-09-30",
                "source": None,
                "recorded_at": "2026-11-25T09:00:00Z",
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(AssetError) as error:
        load_dated_parametre_decision(path=path)
    assert error.value.code == INPUT_INVALID


def test_import_includes_dated_fiche_when_human_decision_is_recorded(tmp_path, monkeypatch):
    path = tmp_path / "dated_parametre_ipch.json"
    path.write_text(
        json.dumps(
            {
                "canonical_key": DATED_KEY,
                "expires_on": "2026-09-30",
                "source": "métadonnées Eurostat lues sur la série déposée",
                "recorded_at": "2026-11-25T09:00:00Z",
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(
        "asset_ia.product.hicp_import.load_dated_parametre_decision",
        lambda: load_dated_parametre_decision(path=path),
    )
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    result = import_candidates(knowledge, knowledge_payloads())
    assert DATED_KEY in result["created"]
    assert not any(row["canonical_key"] == DATED_KEY for row in result["blocked"])
    version = knowledge.versions[f"{DATED_KEY}-v1.0"]
    assert version["expires_on"] == "2026-09-30"


def test_pinned_series_also_target_the_dated_fiche_when_it_is_registered():
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    knowledge.create_item(
        actor="investigation",
        canonical_key=PILOT_DATED_KEY,
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Contributions datées",
        title_en="Dated contributions",
        statement="Test.",
        limits="Test.",
        scope={"period": "2025-01/2026-09"},
        expires_on="2026-09-30",
    )
    ctr_targets = _snapshot_targets("prc_hicp_ctr/M/PC_PNT/EA", knowledge)
    rate_targets = _snapshot_targets("prc_hicp_minr/M/RCH_A/EA", knowledge)
    assert (PILOT_DATED_KEY, "soutient") in ctr_targets
    assert (PILOT_DATED_KEY, "contexte") in rate_targets
    assert len(DATED_SNAPSHOT_LINKS) == 2


def test_dated_primary_release_satisfies_kc06_critique():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    knowledge = CoreKnowledge(governance, library=library)
    knowledge.create_item(
        actor="investigation",
        canonical_key=PILOT_DATED_KEY,
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Contributions datées",
        title_en="Dated contributions",
        statement="Test.",
        limits="Test.",
        scope={"period": "2025-01/2026-09"},
        expires_on="2026-09-30",
    )
    document = library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Euro indicators",
        language="en",
        published_on=date(2026, 11, 18),
        version_published_on=date(2026, 11, 18),
        license_class="libre",
        doc_type="article_revu",
    )
    document["tier"] = 1
    link_dated_primary_release(knowledge, document)
    from asset_ia.product.hicp_pilot import evidence_coverage

    row = next(r for r in evidence_coverage(knowledge) if r["canonical_key"] == PILOT_DATED_KEY)
    assert row["kc06_ready"] is True