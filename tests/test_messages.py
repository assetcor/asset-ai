import pytest

from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.messages import build_message


def test_known_message_is_accepted():
    message = build_message(
        message_type="knowledge.get",
        message_id="msg-20261116-000931",
        task_id="task-0041",
        run_id="run-20261116-000412",
        sent_at="2026-11-16T18:00:00Z",
        sender="orchestrator",
        payload={"key": "ck.finance.taux_sans_risque"},
    )
    assert message["schema_version"] == "1"


def test_unknown_message_type_is_refused():
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="agent.do_anything",
            message_id="msg-20261116-000931",
            task_id="task-0041",
            sent_at="2026-11-16T18:00:00Z",
            sender="orchestrator",
            payload={},
        )
    assert caught.value.code == INPUT_INVALID


def test_non_utc_timestamp_is_refused():
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="gov.event.log",
            message_id="msg-20261116-000931",
            task_id="task-0041",
            sent_at="2026-11-16T19:00:00+01:00",
            sender="orchestrator",
            payload={
                "actor": "orchestrator",
                "action": "event.test",
                "object_id": "run-20261116-000412",
            },
        )
    assert caught.value.code == INPUT_INVALID
