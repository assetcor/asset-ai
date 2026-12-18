"""Partie 7.4 — coûts et plafonds. Aucun quota OpenAlex inventé."""

from datetime import datetime, timezone

from asset_ia.contracts import load_json
from asset_ia.governance.costs import FALLBACK, PERIOD_CAP, TASK_CAP, summarize
from asset_ia.governance.store import Governance
from asset_ia.clock import Clock
from asset_ia.ids import new_object_id


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
DOC = "doc-2026-000123"


def _gov():
    gov = Governance(Clock(START))
    gov.register_object(
        actor="source_adapter",
        object_id=DOC,
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    return gov


def test_catalog_caps_are_zero_and_openalex_unspecified():
    catalog = load_json("cost_caps_7_4.v1.json")
    assert catalog["task_cap"] == "0"
    assert catalog["period_cap"] == "0"
    assert catalog["fallback"]["task"] == "refuse"
    assert catalog["fallback"]["period"] == "refuse"
    assert catalog["daily_api_caps"]["openalex"] is None
    assert TASK_CAP == 0
    assert PERIOD_CAP == 0
    assert FALLBACK == "refuse"


def test_summarize_splits_hosting_storage_ocr_and_service():
    gov = _gov()
    task = new_object_id("task-", now=START)
    run_id = gov.start_run(
        actor="gateway",
        task_id=task,
        component="investigation",
        inputs=[DOC],
        skill_id="skill.plan_recherche",
        skill_version="1",
        model="aucun",
        model_version="0",
    )
    gov.finish_run(
        run_id,
        actor="gateway",
        status="succeeded",
        cost_usd="0",
        cost_kind="ocr",
        service="openalex",
    )
    report = summarize(gov)
    assert report["by_kind"]["ocr"] == "0"
    assert report["by_kind"]["hosting"] == "0"
    assert report["by_kind"]["storage"] == "0"
    assert report["by_service"]["openalex"] == "0"
    assert report["by_task"][task] == "0"
    assert report["by_model"]["aucun"] == "0"
