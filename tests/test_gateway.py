from pathlib import Path

import pytest

from agents.gateway import GatewayRequest, ModelGateway, ObjectInput
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id


def _request(**overrides):
    fields = dict(
        task_id="task-0041",
        component="investigation",
        model_alias="analysis",
        inputs=(ObjectInput("doc-2026-000123", "public"),),
        output_schema={"type": "object"},
        skill_id="skill.plan_recherche",
        skill_version="1",
    )
    fields.update(overrides)
    return GatewayRequest(**fields)


def _only_run(gateway):
    runs = list(gateway.governance.runs.values())
    assert len(runs) == 1
    return runs[0]


def test_unconfirmed_alias_is_refused_and_recorded():
    gateway = ModelGateway()
    with pytest.raises(AssetError) as caught:
        gateway.execute(_request())
    assert caught.value.code == PRECONDITION_FAILED
    run = _only_run(gateway)
    assert run["status"] == "refused"
    assert run["outputs"] == []
    assert run["inputs"] == ["doc-2026-000123"]
    assert run["skill_version"] == "1"
    assert run["task_id"] == "task-0041"
    assert "api_key" not in run


def test_player_data_is_blocked_and_journalized():
    gateway = ModelGateway(
        aliases={
            "aliases": {
                "analysis": {
                    "status": "confirme",
                    "provider": "exemple",
                    "model_id": "exemple-non-appele",
                }
            }
        }
    )
    document = new_object_id("doc-")
    with pytest.raises(AssetError) as caught:
        gateway.execute(
            _request(inputs=(ObjectInput(document, "donnees_joueurs"),))
        )
    assert caught.value.code == OUT_OF_DOMAIN
    assert "donnees_joueurs" in caught.value.cause
    # GV-04 : données de joueurs refusées vers un fournisseur externe.
    run = _only_run(gateway)
    assert run["error_code"] == OUT_OF_DOMAIN
    assert run["outputs"] == []
    assert any(event["action"] == "external_call.blocked" for event in gateway.governance.journal.events)


def test_confirmed_alias_still_does_not_call_out():
    gateway = ModelGateway(
        aliases={
            "aliases": {
                "analysis": {
                    "status": "confirme",
                    "provider": "exemple",
                    "model_id": "exemple-non-appele",
                }
            }
        }
    )
    with pytest.raises(AssetError) as caught:
        gateway.execute(_request())
    assert "non branché" in caught.value.cause
    assert _only_run(gateway)["outputs"] == []


def test_internal_data_needs_an_explicit_task_flag():
    gateway = ModelGateway()
    with pytest.raises(AssetError) as caught:
        gateway.execute(_request(inputs=(ObjectInput("doc-2026-000123", "interne"),)))
    assert caught.value.code == OUT_OF_DOMAIN
    with pytest.raises(AssetError) as allowed:
        gateway.execute(
            _request(
                inputs=(ObjectInput("doc-2026-000123", "interne"),),
                task_requires_internal=True,
            )
        )
    assert allowed.value.code == PRECONDITION_FAILED


def test_empty_inputs_have_no_data_class():
    gateway = ModelGateway()
    with pytest.raises(AssetError) as caught:
        gateway.execute(_request(inputs=()))
    assert caught.value.code == INPUT_INVALID


def test_gateway_module_has_no_http_client():
    source = Path("src/asset_ia/gateway.py").read_text(encoding="utf-8")
    for forbidden in ("urllib", "requests", "httpx", "anthropic", "mistral"):
        assert forbidden not in source
