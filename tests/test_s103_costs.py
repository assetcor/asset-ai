"""S10.3 — coûts depuis gov_runs. Plafond 0 ; dépassement journalisé."""

from datetime import datetime, timezone

from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.governance.costs import FALLBACK, TASK_CAP, summarize
from asset_ia.governance.store import Governance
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


def _run(gov, *, task_id, cost, model="aucun"):
    run_id = gov.start_run(
        actor="gateway",
        task_id=task_id,
        component="investigation",
        inputs=[DOC],
        skill_id="skill.plan_recherche",
        skill_version="1",
        model=model,
        model_version="0",
    )
    return gov.finish_run(
        run_id,
        actor="gateway",
        status="succeeded",
        cost_usd=cost,
    )


def test_summarize_groups_by_task_and_model():
    gov = _gov()
    task = new_object_id("task-", now=START)
    _run(gov, task_id=task, cost="0", model="aucun")
    _run(gov, task_id=task, cost="0", model="aucun")
    report = summarize(gov)
    assert report["by_task"][task] == "0"
    assert report["by_model"]["aucun"] == "0"
    assert report["by_component"]["investigation"] == "0"
    assert TASK_CAP == 0
    assert FALLBACK == "refuse"


def test_overrun_is_detected_and_journalized():
    gov = _gov()
    task = new_object_id("task-", now=START)
    _run(gov, task_id=task, cost="0.01", model="exemple")
    report = summarize(gov)
    assert report["overruns"]
    assert report["by_task"][task] == "0.01"
    assert any(event["action"] == "alert.cost.overrun" for event in gov.journal.events)
    assert gov.cost_alerts[0]["task_id"] == task
    assert gov.cost_alerts[0]["fallback"] == "refuse"


def test_unattributed_cost_without_task_is_impossible():
    gov = _gov()
    try:
        gov.start_run(
            actor="gateway",
            task_id="not-a-task",
            component="investigation",
            inputs=[DOC],
            skill_id="skill.plan_recherche",
            skill_version="1",
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("exécution sans task_id acceptée")
