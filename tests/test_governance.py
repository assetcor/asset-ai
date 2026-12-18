from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from asset_ia.clock import Clock, format_paris
from asset_ia.errors import (
    INPUT_INVALID,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)
from asset_ia.governance import Governance

DOC = "doc-2026-000123"
REPORT = "apr-aai-20261021-v3"
NOTE = "ck.demande.elasticite_prix"
START = datetime(2026, 11, 16, 12, 0, tzinfo=timezone.utc)


def _gov():
    return Governance(Clock(START))


def _document(gov, object_id=DOC, version="1"):
    return gov.register_object(
        actor="source_adapter",
        object_id=object_id,
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label=version,
    )


def test_tgv01_wrong_prefix_is_refused():
    gov = _gov()
    with pytest.raises(AssetError) as caught:
        gov.register_object(
            actor="orchestrator",
            object_id="task-0041",
            object_type="tache",
            data_class="interne",
            provenance={"author": "porteur"},
        )
    assert caught.value.code == INPUT_INVALID


def test_gc02_published_object_needs_provenance():
    gov = _gov()
    with pytest.raises(AssetError) as caught:
        gov.register_object(
            actor="source_adapter",
            object_id=DOC,
            object_type="document",
            data_class="public",
            provenance={},
        )
    assert caught.value.code == PRECONDITION_FAILED


def test_player_data_stays_out_of_the_registry():
    gov = _gov()
    with pytest.raises(AssetError) as caught:
        gov.register_object(
            actor="asset_play_pipeline",
            object_id="apc-20261021-1017",
            object_type="copie",
            data_class="donnees_joueurs",
            provenance={"author": "pipeline"},
        )
    assert caught.value.code == OUT_OF_DOMAIN


def test_gc03_reconciliation_detects_a_gap():
    gov = _gov()
    _document(gov)
    assert gov.reconcile("library", {DOC})["consistent"] is True
    report = gov.reconcile("library", set())
    assert DOC in report["missing_in_module"]
    with pytest.raises(AssetError) as caught:
        gov.require_consistent("library", set())
    assert caught.value.code == PRECONDITION_FAILED


def test_tgv02_journal_rejects_mutation():
    gov = _gov()
    _document(gov)
    with pytest.raises(AssetError) as caught:
        gov.journal.update(1, action="falsifie")
    assert caught.value.code == OUT_OF_DOMAIN
    with pytest.raises(AssetError) as deleted:
        gov.journal.delete(1)
    assert deleted.value.code == OUT_OF_DOMAIN


def test_tgv03_chain_breaks_when_a_row_is_altered():
    gov = _gov()
    _document(gov)
    gov.journal.verify()
    gov.journal._events[0]["action"] = "falsifie"
    with pytest.raises(AssetError) as caught:
        gov.journal.verify()
    assert caught.value.code == PRECONDITION_FAILED


def test_tgv06_pipeline_cannot_read_another_module():
    gov = _gov()
    _document(gov)
    with pytest.raises(AssetError) as caught:
        gov.read(actor="asset_play_pipeline", object_id=DOC)
    assert caught.value.code == PRECONDITION_FAILED
    assert gov.read(actor="investigation", object_id=DOC)["object_id"] == DOC


def test_tgv14_search_drops_unauthorized_hits_before_ranking():
    gov = _gov()
    _document(gov)
    gov.register_object(
        actor="asset_play_pipeline",
        object_id=REPORT,
        object_type="rapport",
        data_class="public",
        provenance={"author": "pipeline"},
        version_label="v3",
    )
    found = gov.search(
        actor="asset_play_pipeline",
        ranked=[
            {"object_id": DOC, "score": 100},
            {"object_id": REPORT, "score": 1},
        ],
    )
    assert [item["object_id"] for item in found] == [REPORT]


def test_relation_requires_both_objects():
    gov = _gov()
    _document(gov)
    with pytest.raises(AssetError) as caught:
        gov.add_relation(
            actor="investigation",
            from_id=DOC,
            to_id=NOTE,
            relation="cites",
        )
    assert caught.value.code == PRECONDITION_FAILED
    gov.register_object(
        actor="investigation",
        object_id=NOTE,
        object_type="fiche",
        data_class="interne",
        provenance={"author": "analyste"},
        version_label="1.0",
    )
    relation = gov.add_relation(
        actor="investigation",
        from_id=NOTE,
        to_id=DOC,
        relation="cites",
    )
    assert relation["relation"] == "cites"


def test_tgv07_manifest_reproduces_pinned_versions():
    gov = _gov()
    _document(gov)
    manifest_id = gov.create_manifest(
        actor="orchestrator",
        task_id="task-0041",
        as_of=START,
        items=[{"id": DOC, "version": "1", "module": "library"}],
        models=[{"name": "aucun", "role": "calcul"}],
        methods=[{"method_id": "F0", "version": "0"}],
    )
    assert gov.reproduce(manifest_id) == [
        {"id": DOC, "version": "1", "module": "library"}
    ]
    with pytest.raises(AssetError) as caught:
        gov.create_manifest(
            actor="orchestrator",
            task_id="task-0041",
            as_of=START,
            items=[{"id": DOC, "version": "9", "module": "library"}],
            models=[{"name": "aucun", "role": "calcul"}],
        )
    assert caught.value.code == PRECONDITION_FAILED


def test_run_closes_once_with_a_typed_code():
    gov = _gov()
    run_id = gov.start_run(
        actor="gateway",
        task_id="task-0041",
        component="investigation",
        inputs=[DOC],
        skill_id="skill.plan_recherche",
        skill_version="1",
    )
    assert run_id in gov.objects
    gov.finish_run(
        run_id,
        actor="gateway",
        status="refused",
        error_code=PRECONDITION_FAILED,
        outputs=[],
    )
    with pytest.raises(AssetError) as caught:
        gov.finish_run(
            run_id,
            actor="gateway",
            status="failed",
            error_code=PRECONDITION_FAILED,
        )
    assert caught.value.code == PRECONDITION_FAILED
    other = gov.start_run(
        actor="gateway",
        task_id="task-0041",
        component="investigation",
        inputs=[DOC],
        skill_id="skill.plan_recherche",
        skill_version="1",
    )
    with pytest.raises(AssetError) as money:
        gov.finish_run(other, actor="gateway", status="succeeded", cost_usd=1.5)
    assert money.value.code == INPUT_INVALID


def test_tgv08_tgv09_tgv10_forecast_rules():
    gov = _gov()
    _document(gov)
    manifest_id = gov.create_manifest(
        actor="orchestrator",
        task_id="task-0041",
        as_of=START,
        items=[{"id": DOC, "version": "1", "module": "library"}],
        models=[{"name": "aqe", "role": "calcul"}],
    )
    common = dict(
        actor="aqe",
        target="exemple",
        variable_definition="grandeur de test",
        horizon_hours=24,
        due_at=START + timedelta(hours=24),
        prediction_kind="valeur",
        prediction={"value": "1", "unit": "1"},
        method_refs=[{"method_id": "F0", "version": "0"}],
        inputs_manifest_id=manifest_id,
        model_info={"name": "aqe", "version": "0"},
        limits="cas de test",
        created_by="aqe",
    )
    with pytest.raises(AssetError) as missing:
        gov.record_forecast(**common, baseline={})
    assert missing.value.code == PRECONDITION_FAILED
    forecast_id = gov.record_forecast(**common, baseline={"label": "naif"})
    with pytest.raises(AssetError) as amended:
        gov.amend_forecast(forecast_id, prediction={"value": "2", "unit": "1"})
    assert amended.value.code == PRECONDITION_FAILED
    with pytest.raises(AssetError) as early:
        gov.record_outcome(
            actor="source_data",
            forecast_id=forecast_id,
            observed_at=START,
            observed={"value": "1", "unit": "1"},
            data_source={"source": "jeu-de-test", "as_of": "2026-11-16T12:00:00Z"},
        )
    assert early.value.code == PRECONDITION_FAILED
    gov.clock.moment = START + timedelta(hours=24)
    outcome = gov.record_outcome(
        actor="source_data",
        forecast_id=forecast_id,
        observed_at=START + timedelta(hours=24),
        observed={"value": "1", "unit": "1"},
        data_source={"source": "jeu-de-test", "as_of": "2026-11-17T12:00:00Z"},
    )
    assert outcome["forecast_id"] == forecast_id


def test_tgv15_skill_change_without_a_new_version_is_refused(tmp_path):
    gov = _gov()
    path = tmp_path / "SKILL.md"
    path.write_bytes(b"procedure\n")
    gov.register_skill(
        actor="orchestrator",
        skill_id="skill.plan_recherche",
        version_label="1",
        purpose="Mener une recherche",
        audience="agent_runtime",
        path=path,
        owner="porteur",
    )
    gov.verify_skill("skill.plan_recherche", "1")
    path.write_bytes(b"procedure modifiee\n")
    with pytest.raises(AssetError) as caught:
        gov.verify_skill("skill.plan_recherche", "1")
    assert caught.value.code == PRECONDITION_FAILED
    gov.register_skill(
        actor="orchestrator",
        skill_id="skill.plan_recherche",
        version_label="2",
        purpose="Mener une recherche",
        audience="agent_runtime",
        path=path,
        owner="porteur",
    )
    gov.verify_skill("skill.plan_recherche", "2")


def test_paris_display_uses_the_winter_offset():
    moment = datetime(2026, 11, 16, 23, 30, tzinfo=timezone.utc)
    assert format_paris(moment).startswith("2026-11-17T00:30:00+0100")


def test_migration_enables_row_security_and_blocks_mutation():
    sql = Path("akb/migrations/0001_gov_socle.sql").read_text(encoding="utf-8")
    tables = [
        "gov_objects",
        "gov_relations",
        "gov_runs",
        "gov_event_log",
        "gov_manifests",
        "gov_forecasts",
        "gov_forecast_outcomes",
        "gov_sources",
        "gov_skills",
        "gov_embedding_models",
    ]
    for table in tables:
        assert f"create table {table} " in sql
        assert f"alter table {table} enable row level security;" in sql
        assert f"alter table {table} force row level security;" in sql
        assert f"create policy {table}_no_client" in sql
    assert "gov_event_log_append_only" in sql
    assert "gov_forecasts_append_only" in sql
    assert "OUT_OF_DOMAIN objet immuable" in sql
