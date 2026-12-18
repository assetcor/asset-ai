"""Partie 6.2 — message générique entre agents."""

import pytest

from asset_ia.contracts import load_json, validate
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.messages import accept, build_message


REQUIRED = [
    "message_type",
    "schema_version",
    "message_id",
    "task_id",
    "sent_at",
    "sender",
    "payload",
]


def test_schema_matches_guide_6_2():
    schema = load_json("message.v1.json")
    assert schema["$id"] == "contracts/message.v1.json"
    assert schema["required"] == REQUIRED
    assert schema["properties"]["schema_version"]["const"] == "1"
    assert "run_id" in schema["properties"]
    assert "interpretation" in schema["properties"]
    assert schema["properties"]["interpretation"]["properties"]["kind"]["const"] == "interpretation"


def _ok(**overrides):
    message = dict(
        message_type="knowledge.get",
        schema_version="1",
        message_id="msg-20261102-000931",
        task_id="task-0041",
        run_id="run-20261102-000412",
        sent_at="2026-11-02T09:30:00Z",
        sender="orchestrator",
        payload={"key": "ck.finance.taux_sans_risque"},
    )
    message.update(overrides)
    return message


def test_guide_example_is_accepted_in_and_out():
    message = build_message(
        message_type="knowledge.get",
        message_id="msg-20261102-000931",
        task_id="task-0041",
        run_id="run-20261102-000412",
        sent_at="2026-11-02T09:30:00Z",
        sender="orchestrator",
        payload={"key": "ck.finance.taux_sans_risque"},
    )
    again = accept(message)
    assert again["schema_version"] == "1"
    assert again["message_type"] == "knowledge.get"


def test_incompatible_schema_version_is_refused():
    with pytest.raises(AssetError) as caught:
        accept(_ok(schema_version="2"))
    assert caught.value.code == INPUT_INVALID


def test_extra_field_is_refused():
    built = build_message(
        message_type="knowledge.get",
        message_id="msg-20261102-000931",
        task_id="task-0041",
        sent_at="2026-11-02T09:30:00Z",
        sender="orchestrator",
        payload={"key": "ck.finance.taux_sans_risque"},
    )
    built["commentaire"] = "le cours vaut 10"
    with pytest.raises(AssetError) as caught:
        validate("message.v1.json", built)
    assert caught.value.code == INPUT_INVALID


def test_float_in_payload_is_refused():
    with pytest.raises(AssetError) as caught:
        accept(_ok(payload={"key": "ck.finance.taux_sans_risque", "x": 1.5}))
    assert caught.value.code == INPUT_INVALID


def test_interpretation_without_digit_is_accepted():
    message = build_message(
        message_type="knowledge.get",
        message_id="msg-20261102-000931",
        task_id="task-0041",
        sent_at="2026-11-02T09:30:00Z",
        sender="orchestrator",
        payload={"key": "ck.finance.taux_sans_risque"},
        interpretation={"kind": "interpretation", "text": "lecture qualitative"},
    )
    assert message["interpretation"]["kind"] == "interpretation"


def test_interpretation_with_digit_is_refused():
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="knowledge.get",
            message_id="msg-20261102-000931",
            task_id="task-0041",
            sent_at="2026-11-02T09:30:00Z",
            sender="orchestrator",
            payload={"key": "ck.finance.taux_sans_risque"},
            interpretation={"kind": "interpretation", "text": "le cours vaut 10"},
        )
    assert caught.value.code == INPUT_INVALID
